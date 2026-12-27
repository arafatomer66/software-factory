"""The production line: issue in, tested change out. Works on a local copy and never pushes."""
import difflib
import json
import shutil
import subprocess
from collections import Counter
from pathlib import Path

from factory import gates
from factory.agents import MODELS, AgentError

DONE = {"not_a_bug", "duplicate", "released"}


class Stopped(Exception):
    """Somebody pulled the kill switch."""


def git(cwd, *args):
    done = subprocess.run(
        ["git", "-c", "user.name=factory", "-c", "user.email=factory@localhost", *args],
        cwd=cwd, capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {done.stderr.strip() or done.stdout.strip()}")
    return done.stdout


class Factory:
    def __init__(self, workspace, agents, say=print):
        self.workspace = Path(workspace).resolve()
        self.main = self.workspace / "main"
        self.agents, self.say = agents, say
        self.state_file = self.workspace / "state.json"
        self.stop_file = self.workspace / "STOP"
        self.tickets = json.loads(self.state_file.read_text()) if self.state_file.exists() else {}

    @property
    def config(self):
        """Always read from main, so a branch can't loosen its own rules."""
        return json.loads((self.main / "factory.json").read_text())

    def setup(self, app):
        """Copy the app into the workspace as its own git repo."""
        if self.main.exists():
            return
        self.workspace.mkdir(parents=True, exist_ok=True)
        if (Path(app) / ".git").exists():
            git(self.workspace, "clone", "-q", "--no-hardlinks", str(Path(app).resolve()), "main")
            git(self.main, "remote", "remove", "origin")
            git(self.main, "checkout", "-q", "-B", "main")
            if not (self.main / "factory.json").exists():
                shutil.rmtree(self.main)
                raise SystemExit("factory.json isn't committed in your app yet. Commit it, then run again.")
        else:
            shutil.copytree(app, self.main, ignore=shutil.ignore_patterns("__pycache__"))
            git(self.main, "init", "-q")
            git(self.main, "checkout", "-q", "-B", "main")
            git(self.main, "add", "-A")
            git(self.main, "commit", "-q", "-m", "Start")
        self.prepare(self.main)

    # state

    def update(self, ticket, status=None, **fields):
        ticket.update(fields)
        if status:
            ticket["status"] = status
        self.state_file.write_text(json.dumps(self.tickets, indent=2))

    def log(self, ticket, stage, text):
        ticket["log"].append(f"{stage}: {text}")
        self.update(ticket)
        self.say(f"  {ticket['id']}  {stage:<10} {text.splitlines()[0]}")

    def check_switch(self):
        if self.stop_file.exists():
            raise Stopped("the kill switch is on")

    def ask(self, role, ticket, cwd=None, /, **context):
        self.check_switch()
        model = {**MODELS, **self.config.get("models", {})}[role]
        try:
            return self.agents.run(role, ticket["id"], context, cwd or self.main, model)
        finally:
            costs = ticket.setdefault("cost", {})
            costs[role] = costs.get(role, 0) + self.agents.last_cost
            self.update(ticket)

    # the line

    def run(self, issues):
        """Sort every new issue first, then build the ready tickets, most urgent first."""
        for file in sorted(Path(issues).glob("*.json")):
            ticket_id = f"T-{file.stem}"
            if self.tickets.get(ticket_id, {}).get("status", "new") == "new":
                self.intake(ticket_id, json.loads(file.read_text()))
        ready = [t for t in self.tickets.values() if t["status"] == "ready"]
        for ticket in sorted(ready, key=lambda t: (t["priority"], t["id"])):
            self.guard(ticket, self.build)

    def guard(self, ticket, step):
        """An agent or git problem stops one ticket, not the whole line."""
        try:
            step(ticket)
        except (AgentError, RuntimeError) as error:
            self.log(ticket, "error", str(error))
            self.update(ticket, "needs_human")

    def intake(self, ticket_id, issue):
        ticket = {"id": ticket_id, "issue": issue, "status": "new", "title": issue["text"][:60], "log": []}
        self.tickets[ticket_id] = ticket
        self.guard(ticket, self.triage)

    def triage(self, ticket):
        known = [f"{t['id']} ({t['status']}): {t['title']}" for t in self.tickets.values() if t is not ticket]
        report = json.dumps(ticket["issue"])
        answer = self.ask("triage", ticket, report=report, known_tickets="\n".join(known))
        verdict, original = answer["verdict"], answer["duplicate_of"]
        if verdict == "duplicate" and (original == ticket["id"] or original not in self.tickets):
            raise AgentError(f"triage named an unknown original: {original!r}")
        self.log(ticket, "triage", f"{verdict}. {answer['reason']}")
        if verdict != "real":
            return self.update(ticket, verdict, duplicate_of=original)
        plan = self.ask("refine", ticket, report=report)
        self.log(ticket, "refine", f"P{plan['priority']} {plan['size']}. {plan['title']}")
        blocked = plan["question"] or (plan["size"] == "large" and "too large for one change")
        if blocked:
            self.log(ticket, "prioritize", f"needs a human: {blocked}")
        self.update(ticket, "needs_human" if blocked else "ready", **plan)

    def build(self, ticket):
        branch, tree = f"factory/{ticket['id']}", self.workspace / "trees" / ticket["id"]
        pattern = self.config.get("regression_test", "tests/test_{ticket}.py")
        regression = pattern.format(ticket=ticket["id"].lower().replace("-", "_"))
        self.drop_tree(tree)
        git(self.main, "worktree", "add", "-q", "-B", branch, str(tree), "main")
        self.prepare(tree)
        self.update(ticket, regression=regression)
        problems = self.implement(ticket, tree, regression)
        if problems:
            self.log(ticket, "escalate", f"stuck after {self.config['max_attempts']} attempts")
            return self.update(ticket, "escalated", problems=problems)
        git(tree, "commit", "-q", "-m", f"{ticket['id']}: {ticket['title']}")
        self.review(ticket, tree, branch)

    def implement(self, ticket, tree, regression):
        """Write, check, feed the problems back, try again. Returns the problems left at the end."""
        problems = []
        for attempt in range(1, self.config["max_attempts"] + 1):
            self.ask("implement", ticket, tree, ticket=self.brief(ticket),
                     regression_test=f"Write it in {regression}", failed_checks="\n".join(problems))
            problems = gates.check_branch(tree, self.main, self.changed(tree), regression, self.config)
            result = f"failed. {problems[0]}" if problems else "all checks passed"
            self.log(ticket, "quality", f"attempt {attempt} {result}")
            self.update(ticket, attempts=attempt)
            if not problems:
                break
        return problems

    def review(self, ticket, tree, branch):
        files = self.changed(tree)
        source = [f for f in files if f != ticket["regression"]]
        radius = gates.blast_radius(source, self.config)
        diff = git(tree, "diff", "main")
        preview = self.preview_diff(tree)
        self.update(ticket, files=source, radius=radius)
        answer = self.ask("review", ticket, tree, ticket=self.brief(ticket), diff=diff)
        self.write_pull_request(ticket, diff, preview, answer)
        if not answer["approve"]:
            self.log(ticket, "review", f"rejected. {'; '.join(answer['problems'])}")
            return self.update(ticket, "needs_human")
        self.log(ticket, "review", f"AI reviewer approved, blast radius {radius}")
        if radius == "high" and "rules" in self.config["commands"] and not self.rules_hold(ticket, tree):
            return self.update(ticket, "needs_human")
        if radius in self.config["auto_merge"]:
            return self.release(ticket)
        self.log(ticket, "review", "waiting for an engineer")
        self.update(ticket, "waiting_review")

    def rules_hold(self, ticket, tree):
        passed, output = gates.run_command(self.config["commands"]["rules"], tree)
        self.log(ticket, "rules", output or "no output")
        return passed

    def approve(self, ticket_id):
        """An engineer says yes. The change still has to pass staging."""
        ticket = self.tickets.get(ticket_id)
        if not ticket or ticket["status"] != "waiting_review":
            raise SystemExit(f"{ticket_id} isn't waiting for review")
        self.log(ticket, "review", "engineer approved")
        self.guard(ticket, self.release)

    def release(self, ticket):
        """Merge into staging, test it there, and only then move main."""
        self.check_switch()
        staging = self.workspace / "trees" / "staging"
        self.drop_tree(staging)
        git(self.main, "worktree", "add", "-q", "-B", "staging", str(staging), "main")
        try:
            self.prepare(staging)
            git(staging, "merge", "-q", "--no-ff", "-m", f"Merge {ticket['id']}", f"factory/{ticket['id']}")
            if not self.staging_passes(ticket, staging):
                return self.update(ticket, "needs_human")
            self.check_switch()
            git(self.main, "merge", "-q", "--ff-only", "staging")
        finally:
            self.drop_tree(staging)
        self.drop_tree(self.workspace / "trees" / ticket["id"])
        self.update(ticket, "released")
        self.log(ticket, "release", "merged to main, ticket closed")

    def staging_passes(self, ticket, staging):
        commands = self.config["commands"]
        problems = gates.static_problems(staging, self.config)
        for name in ["smoke", "tests"] + (["rules"] if ticket["radius"] == "high" else []):
            if name not in commands:
                continue
            passed, output = gates.run_command(commands[name], staging)
            if not passed:
                problems.append(f"{name} failed:\n{output}")
        if problems:
            self.log(ticket, "staging", problems[0])
            return False
        self.log(ticket, "staging", "all checks passed")
        screen = self.preview(staging)
        answer = self.ask("qa", ticket, staging, acceptance="\n".join(ticket["acceptance"]), app_output=screen)
        self.log(ticket, "qa", f"{'passed' if answer['passed'] else 'failed'}. {answer['notes']}")
        return answer["passed"]

    # helpers

    def drop_tree(self, tree):
        if tree.exists():
            git(self.main, "worktree", "remove", "--force", str(tree))

    def changed(self, tree):
        git(tree, "add", "-A")
        return git(tree, "diff", "--cached", "--name-only", "--no-renames", "main").splitlines()

    def brief(self, ticket):
        lines = [ticket["title"], f"Scope: {ticket['scope']}", "Steps:", *ticket["steps"], "Done when:"]
        return "\n".join(lines + ticket["acceptance"])

    def prepare(self, tree):
        """Install what the app needs, if factory.json has a setup command."""
        command = self.config["commands"].get("setup")
        if command:
            passed, output = gates.run_command(command, tree, timeout=900)
            if not passed:
                raise RuntimeError(f"setup failed: {output}")
            # Drop what setup changed, like a new lockfile. Ignored folders such as node_modules stay.
            git(tree, "checkout", "-q", "--", ".")
            git(tree, "clean", "-fdq")

    def preview(self, tree):
        command = self.config["commands"].get("preview")
        return gates.run_command(command, tree)[1] if command else ""

    def preview_diff(self, tree):
        """The text version of before and after screenshots."""
        before, after = self.preview(self.main).splitlines(), self.preview(tree).splitlines()
        return "\n".join(difflib.unified_diff(before, after, "before", "after", lineterm="", n=0))

    def write_pull_request(self, ticket, diff, preview, answer):
        folder = self.workspace / "pull-requests"
        folder.mkdir(exist_ok=True)
        problems = "".join(f"- {p}\n" for p in answer["problems"]) or "Nothing found.\n"
        (folder / f"{ticket['id']}.md").write_text(
            f"# {ticket['id']}: {ticket['title']}\n\n"
            f"Blast radius: **{ticket['radius']}**. Attempts: {ticket['attempts']}.\n\n"
            f"## What the user sees\n\n```diff\n{preview or 'no visible change'}\n```\n\n"
            f"## AI reviewer\n\n{problems}\n## Code\n\n```diff\n{diff}```\n")

    def report(self):
        """The observability layer: where does the work go, and what needs a person?"""
        tickets = list(self.tickets.values())
        lines = [f"  {t['id']}  {t['status']:<15} {t['title']}" for t in tickets]
        waiting = [t["id"] for t in tickets if t["status"] not in DONE]
        lines += ["", f"Needs a human: {', '.join(waiting) or 'nothing'}"]
        spots = Counter(f for t in tickets for f in t.get("files", []))
        lines += ["Files changed most: " + (", ".join(f"{f} ({n})" for f, n in spots.most_common(5)) or "none")]
        built = [t["attempts"] for t in tickets if "attempts" in t]
        if built:
            lines.append(f"Attempts per ticket: {sum(built) / len(built):.1f}")
        lines += self.cost_report(tickets)
        return "\n".join(lines)

    def cost_report(self, tickets):
        """What Claude Code says each call cost at API prices. Empty for the offline demo."""
        roles = Counter()
        for ticket in tickets:
            roles.update(ticket.get("cost", {}))
        total = sum(roles.values())
        if not total:
            return []
        lines = ["", f"Agent cost: ${total:.2f} for {len(tickets)} reports, ${total / len(tickets):.2f} each"]
        return lines + [f"  {role:<10} ${cost:.2f}" for role, cost in roles.most_common()]

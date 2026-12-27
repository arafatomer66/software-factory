"""Builds the website into docs/, which GitHub Pages serves.

    pip install -r site/requirements.txt
    python3 site/build.py

Edit the .md files or site/, run this, commit docs/.
"""
import html
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

import markdown

import bn

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from demo.replay import SCRIPT  # noqa: E402
from factory.agents import ReplayAgents  # noqa: E402
from factory.pipeline import Factory  # noqa: E402

SITE, OUT = ROOT / "site", ROOT / "docs"
REPO = "https://github.com/arafatomer66/software-factory"
URL = "https://arafatomer66.github.io/software-factory/"
STATIONS = [("Triage", "agent"), ("Ticket", "agent"), ("Code", "agent"), ("Checks", "check"),
            ("Review", "agent"), ("Engineer", "human"), ("Staging", "place"), ("Released", "place")]
AT = {"triage": "Triage", "refine": "Ticket", "quality": "Checks", "escalate": "Engineer", "review": "Review",
      "rules": "Checks", "staging": "Staging", "qa": "Staging", "release": "Released"}
REPORTS = {  # button and ending, in the order shown
    "T-005": ("I got charged twice", "Fixed, checked against the payment rule, and released once a person said yes."),
    "T-006": ("Tax is a cent off", "Three bad attempts, three different checks caught them. Now it's a person's job."),
    "T-001": ("The price shows $5.5", "Low risk, so it shipped by itself after one correction."),
    "T-004": ("A coupon made the total negative", "Fixed and tested. It touches prices, so it waits for an engineer."),
    "T-002": ("Prices miss the last zero", "Already known. No expensive agent was used."),
    "T-003": ("I'd like a blue button", "Not a bug. Dropped in one cheap step."),
}
ABOUT = ["What changes, and what it won't do", "Eight questions, and what to fix first", "The four jobs, and what to tell the team",
         "Every station, and the tools you already have for it", "What lets you sleep without reading every line",
         "What agents may touch, and answers for your security team", "Eight steps, with files to copy",
         "Phases, gates, and when to stop", "What you'll pay, and if it pays back", "Six numbers that matter",
         "Limits, and a weekly habit", "A small one to run and show people", "Real numbers, and what they don't prove"]
DOCUMENTS = [("readiness-check.md", "Readiness check"), ("pilot-plan.md", "Pilot plan"), ("risk-policy.md", "Risk policy"),
             ("business-case.md", "Business case"), ("scorecard.md", "Monthly scorecard"), ("stuck-agent-review.md", "Stuck agent review")]
WORKFLOWS = [("examples/github/factory-checks.yml", "Checks, no AI"), ("examples/github/CODEOWNERS", "Who approves what"),
             ("examples/github/factory-fix.yml", "Fix from a label"), ("examples/github/factory-review.yml", "AI review"),
             ("examples/github/factory-triage.yml", "Triage, read only"), ("templates/CLAUDE.md", "Rules for agents")]


EN = {
    "lang": "en", "folder": "", "nav": ["Ready?", "90 days", "Cost", "Templates", "Guide"], "stations": [name for name, _ in STATIONS],
    "reports": REPORTS, "about": ABOUT, "documents": [(f"templates/{f}", name) for f, name in DOCUMENTS], "workflows": WORKFLOWS,
    "title": "How to set up a software factory in your company", "read": "Read", "home": "home.html",
    "description": "Who you need, how to keep it safe, what it costs, and a 90 day plan with files to copy.",
    "footer": 'The idea comes from <a href="https://www.youtube.com/watch?v=WOhJflEz3mY">software factory explained by a Senior Engineer</a> by theSeniorDev. This project isn\'t connected to them.',
}
BN = {
    "lang": "bn", "folder": "bn/", "nav": bn.NAV, "stations": bn.STATIONS, "reports": bn.REPORTS, "about": bn.ABOUT,
    "documents": [(f"bn/templates/{f}", name) for (f, _), name in zip(DOCUMENTS, bn.DOCUMENTS)],
    "workflows": [(path, name) for (path, _), name in zip(WORKFLOWS, bn.WORKFLOWS)],
    "title": bn.TITLE, "read": bn.READ, "home": "home.bn.html", "description": bn.DESCRIPTION, "footer": bn.FOOTER,
}


def demo_runs():
    """Run the offline demo and keep its real log, so the page can't drift from the code."""
    with tempfile.TemporaryDirectory() as folder:
        factory = Factory(Path(folder) / "work", ReplayAgents(SCRIPT), say=lambda text: None)
        factory.setup(ROOT / "demo/app")
        factory.run(ROOT / "demo/issues")
        factory.approve("T-005")
    runs = []
    for ticket_id in REPORTS:
        steps = []
        for entry in factory.tickets[ticket_id]["log"]:
            stage, text = entry.splitlines()[0].split(": ", 1)
            at = "Engineer" if "engineer" in text else AT[stage]
            if stage == "quality" and "attempt 1 " in text:
                steps.append({"stage": "implement", "at": "Code", "text": "writes a fix and a test", "bad": False})
            steps.append({"stage": stage, "at": at, "text": text, "bad": "failed" in text or stage == "escalate"})
        runs.append(steps)
    return runs


def page(t, title, about, body, path, script=""):
    """path is the page inside its language folder, so the same path is the other language's page."""
    up = "../" * path.count("/")
    root = up + ("../" if t["folder"] else "")
    other = BN if t is EN else EN

    def link(target, name):
        mark = ' aria-current="page"' if target.startswith("guide/") and path.startswith("guide/") else ""
        return f'<a href="{up}{target}"{mark}>{name}</a>'
    nav = "".join(map(link, ("index.html#ready", "index.html#plan", "index.html#cost", "index.html#templates", "guide/01-the-idea.html"), t["nav"]))
    switch = f'<a class="lang" lang="{other["lang"]}" hreflang="{other["lang"]}" href="{root}{other["folder"]}{path}">{"বাংলা" if t is EN else "English"}</a>'
    alternates = "".join(f'<link rel="alternate" hreflang="{x["lang"]}" href="{URL}{x["folder"]}{path}">\n' for x in (EN, BN))
    return f"""<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(about)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(about)}">
<meta property="og:image" content="{URL}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
{alternates}<link rel="icon" href="{root}assets/icon.svg">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header class="top"><nav class="wrap" aria-label="Main"><a class="brand" href="{up}index.html">Software Factory</a>{nav}<a href="{REPO}">GitHub</a>{switch}</nav></header>
<main>{body}</main>
<footer><div class="wrap">{t["footer"]} <a href="{REPO}/blob/main/LICENSE">MIT license</a>.</div></footer>
{script}</body>
</html>
"""


def files(items):
    return "".join(f'<li><a href="{REPO}/blob/main/{path}">{name}</a> <code>{Path(path).name}</code></li>' for path, name in items)


def home(t, guides, runs):
    run = json.loads((ROOT / "assets/cost-run.json").read_text())
    mixed, opus = (sum(run["cost_usd"][k].values()) for k in ("mixed", "opus"))
    body = (SITE / t["home"]).read_text().format(
        mixed=f"{mixed:.2f}", opus=f"{opus:.2f}", saving=f"{1 - mixed / opus:.0%}",
        documents=files(t["documents"]), workflows=files(t["workflows"]),
        buttons="".join(f'<button type="button" aria-pressed="false">{html.escape(name)}</button>' for name, _ in t["reports"].values()),
        stations="".join(f'<li class="{kind}" data-at="{at}">{name}</li>' for (at, kind), name in zip(STATIONS, t["stations"])),
        pages="".join(f'<li><a href="guide/{f.stem}.html"><b>{html.escape(title)}</b><span>{about}</span><span>{t["read"]}</span></a></li>'
                      for (f, title), about in zip(guides, t["about"])))
    data = json.dumps([{"outcome": outcome, "log": log} for (_, outcome), log in zip(t["reports"].values(), runs)]).replace("<", "\\u003c")
    script = f'<script id="runs" type="application/json">{data}</script>\n<script src="{"../" if t["folder"] else ""}app.js"></script>\n'
    return page(t, t["title"], t["description"], body, "index.html", script)


def fix_link(match, source):
    link = match[1]
    if re.match(r"https?:|#", link):
        return match[0]
    path, _, anchor = link.partition("#")
    target = (source.parent / path).resolve()
    if not target.exists():
        raise SystemExit(f"Broken link in {source.name}: {link}")
    if target == ROOT / "README.md":
        return 'href="../index.html"'
    if target.parent == source.parent:
        return f'href="{target.stem}.html{"#" + anchor if anchor else ""}"'
    return f'href="{REPO}/blob/main/{target.relative_to(ROOT).as_posix()}"'


def build(t, runs):
    folder = OUT / t["folder"]
    (folder / "guide").mkdir(parents=True, exist_ok=True)
    guides = [(f, f.read_text().split("\n", 1)[0].lstrip("# ")) for f in sorted((ROOT / t["folder"] / "guide").glob("*.md"))]
    assert len(guides) == len(t["about"]), "every guide page needs a line in ABOUT"
    (folder / "index.html").write_text(home(t, guides, runs))
    for (file, title), about in zip(guides, t["about"]):
        body = markdown.markdown(file.read_text(), extensions=["tables", "fenced_code", "toc", "sane_lists"])
        body = re.sub(r'href="([^"]*)"', lambda m: fix_link(m, file), body)
        body = body.replace("[ ] ", "")
        body = body.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
        side = "".join(f'<a href="{f.stem}.html"{" aria-current=page" if f == file else ""}>{html.escape(name)}</a>' for f, name in guides)
        (folder / "guide" / f"{file.stem}.html").write_text(page(
            t, f"{title.split('. ', 1)[1]} | Software Factory", about,
            f'<div class="wrap doc"><nav class="side" aria-label="Guide">{side}</nav><article>{body}</article></div>', f"guide/{file.stem}.html"))
    return len(guides) + 1


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    (OUT / "assets").mkdir(parents=True)
    for name in ("factory.svg", "cost.svg", "og.png", "icon.svg"):
        shutil.copy(ROOT / "assets" / name, OUT / "assets")
    for name in ("style.css", "app.js"):
        shutil.copy(SITE / name, OUT)
    (OUT / ".nojekyll").touch()
    runs = demo_runs()
    print(f"Built {build(EN, runs) + build(BN, runs)} pages into docs/")


if __name__ == "__main__":
    main()

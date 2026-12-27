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

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from demo.replay import SCRIPT  # noqa: E402
from factory.agents import ReplayAgents  # noqa: E402
from factory.pipeline import Factory  # noqa: E402

SITE, OUT = ROOT / "site", ROOT / "docs"
REPO = "https://github.com/arafatomer66/software-factory"
URL = "https://arafatomer66.github.io/software-factory/"
STATIONS = [("Triage", "agent"), ("Ticket", "agent"), ("Code", "agent"), ("Checks", "check"),
            ("Review", "agent"), ("You", "human"), ("Staging", "place"), ("Released", "place")]
AT = {"triage": "Triage", "refine": "Ticket", "quality": "Checks", "escalate": "You", "review": "Review",
      "rules": "Checks", "staging": "Staging", "qa": "Staging", "release": "Released"}
REPORTS = {  # button and ending, in the order shown
    "T-005": ("I got charged twice", "Fixed, checked against the payment rule, and released once a person said yes."),
    "T-006": ("Tax is a cent off", "Three bad attempts, three different checks caught them. Now it's a person's job."),
    "T-001": ("The price shows $5.5", "Low risk, so it shipped by itself after one correction."),
    "T-004": ("A coupon made the total negative", "Fixed and tested. It touches prices, so it waits for you."),
    "T-002": ("Prices miss the last zero", "Already known. No expensive agent was used."),
    "T-003": ("I'd like a blue button", "Not a bug. Dropped in one cheap step."),
}
ABOUT = ["What changes when you build the factory and not the product", "Every station, and where it is in the code",
         "Why you can sleep without reading every line", "Limits, the kill switch, and learning from failures",
         "Every setting, and what to watch for"]


def demo_runs():
    """Run the offline demo and keep its real log, so the page can't drift from the code."""
    with tempfile.TemporaryDirectory() as folder:
        factory = Factory(Path(folder) / "work", ReplayAgents(SCRIPT), say=lambda text: None)
        factory.setup(ROOT / "demo/app")
        factory.run(ROOT / "demo/issues")
        factory.approve("T-005")
    runs = []
    for ticket_id, (_, outcome) in REPORTS.items():
        steps = []
        for entry in factory.tickets[ticket_id]["log"]:
            stage, text = entry.splitlines()[0].split(": ", 1)
            at = "You" if "engineer" in text else AT[stage]
            if stage == "quality" and "attempt 1 " in text:
                steps.append({"stage": "implement", "at": "Code", "text": "writes a fix and a test", "bad": False})
            steps.append({"stage": stage, "at": at, "text": text, "bad": "failed" in text or stage == "escalate"})
        runs.append({"outcome": outcome, "log": steps})
    return runs


def page(title, about, body, up="", current="", script=""):
    def link(target, name):
        mark = ' aria-current="page"' if name == current else ""
        return f'<a href="{up}{target}"{mark}>{name}</a>'
    nav = "".join((link("index.html#how", "How it works"), link("index.html#setup", "Set up"),
                   link("index.html#cost", "Cost"), link("guide/01-the-idea.html", "Guide")))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(about)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(about)}">
<meta property="og:image" content="{URL}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}assets/icon.svg">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<header class="top"><nav class="wrap" aria-label="Main"><a class="brand" href="{up}index.html">Software Factory</a>{nav}<a href="{REPO}">GitHub</a></nav></header>
<main>{body}</main>
<footer><div class="wrap">The idea comes from <a href="https://www.youtube.com/watch?v=WOhJflEz3mY">software factory explained by a Senior Engineer</a> by theSeniorDev. This project isn't connected to them. <a href="{REPO}/blob/main/LICENSE">MIT license</a>.</div></footer>
{script}</body>
</html>
"""


def home(guides):
    run = json.loads((ROOT / "assets/cost-run.json").read_text())
    mixed, opus = (sum(run["cost_usd"][k].values()) for k in ("mixed", "opus"))
    body = (SITE / "home.html").read_text().format(
        repo=REPO, mixed=f"{mixed:.2f}", opus=f"{opus:.2f}", ratio=round(opus / mixed, 3), each=f"{mixed / run['reports']:.2f}",
        buttons="".join(f'<button type="button" aria-pressed="false">{html.escape(name)}</button>' for name, _ in REPORTS.values()),
        stations="".join(f'<li class="{kind}" data-at="{name}">{name}</li>' for name, kind in STATIONS),
        pages="".join(f'<li><a href="guide/{f.stem}.html"><b>{html.escape(t)}</b><span>{about}</span><span>Read</span></a></li>'
                      for (f, t), about in zip(guides, ABOUT)))
    data = json.dumps(demo_runs()).replace("<", "\\u003c")
    script = f'<script id="runs" type="application/json">{data}</script>\n<script src="app.js"></script>\n'
    return page("Software Factory: bug report in, tested fix out",
                "How to set up a factory of AI agents that fixes bugs, with strict checks and a low bill.", body, script=script)


def fix_link(match, source):
    link = match[1]
    if re.match(r"https?:|#", link):
        return match[0]
    path, _, anchor = link.partition("#")
    target = (source.parent / path).resolve()
    if not target.exists():
        raise SystemExit(f"Broken link in {source.name}: {link}")
    if target == ROOT / "README.md":
        return 'href="../index.html#setup"'
    if target.parent == source.parent:
        return f'href="{target.stem}.html{"#" + anchor if anchor else ""}"'
    return f'href="{REPO}/blob/main/{target.relative_to(ROOT).as_posix()}"'


def main():
    guides = [(f, f.read_text().split("\n", 1)[0].lstrip("# ")) for f in sorted((ROOT / "guide").glob("*.md"))]
    shutil.rmtree(OUT, ignore_errors=True)
    (OUT / "guide").mkdir(parents=True)
    (OUT / "assets").mkdir()
    for name in ("factory.svg", "cost.svg", "og.png", "icon.svg"):
        shutil.copy(ROOT / "assets" / name, OUT / "assets")
    for name in ("style.css", "app.js"):
        shutil.copy(SITE / name, OUT)
    (OUT / ".nojekyll").touch()
    (OUT / "index.html").write_text(home(guides))
    for (file, title), about in zip(guides, ABOUT):
        body = markdown.markdown(file.read_text(), extensions=["tables", "fenced_code", "toc", "sane_lists"])
        body = re.sub(r'href="([^"]*)"', lambda m: fix_link(m, file), body)
        body = body.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
        side = "".join(f'<a href="{f.stem}.html"{" aria-current=page" if f == file else ""}>{html.escape(t)}</a>' for f, t in guides)
        (OUT / "guide" / f"{file.stem}.html").write_text(page(
            f"{title.split('. ', 1)[1]} | Software Factory", about,
            f'<div class="wrap doc"><nav class="side" aria-label="Guide">{side}</nav><article>{body}</article></div>', "../", "Guide"))
    print(f"Built {len(guides) + 1} pages into docs/")


if __name__ == "__main__":
    main()

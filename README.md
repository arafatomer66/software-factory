# Software Factory

**Bug report in, tested fix out. A guide to the idea, and a small factory you can run.**

A software factory puts AI agents along the whole path from bug report to release. You stop writing every fix by hand. You build the line that writes them, and you keep the decisions that matter.

![The agentic software factory](assets/factory.svg)

## Run it in a minute

You need Python 3.9+ and git. The demo is offline and free.

```bash
git clone https://github.com/arafatomer66/software-factory.git
cd software-factory
python3 -m factory demo
```

Six reports come in for a tiny shop. Here's what happens to them:

| Report | What the factory does |
|---|---|
| Price shows $5.5 | First fix loses the dollar sign, a test catches it, second fix ships by itself |
| Same thing, other words | Dropped as a duplicate |
| "I prefer a blue button" | Dropped, not a bug |
| Coupon makes the total negative | Fixed, then waits for you because it touches prices |
| Double click charges twice | Fixed, checked against 1,000 click patterns, then waits for you |
| Tax is a cent too low | The agent goes wrong three different ways, so the factory stops and calls you |

The agents' answers in the demo are written by hand, mistakes included. The checks, git branches, merges and staging are real.

## Run it with real agents

You need [Claude Code](https://code.claude.com/docs) installed and signed in. This uses your plan or API credit.

```bash
python3 -m factory run              # work through demo/issues
python3 -m factory status           # every ticket, and what needs you
python3 -m factory approve T-004    # release one you've reviewed
python3 -m factory stop             # kill switch, and resume to go on
```

It works on a copy in `.factory/` and never pushes anywhere. To use your own code, see [Use it on your app](guide/05-use-it-on-your-app.md).

## Read the guide

| | |
|---|---|
| [1. The idea](guide/01-the-idea.md) | What changes when you build the factory and not the product |
| [2. The line](guide/02-the-line.md) | Every station, what it does, and where it is in the code |
| [3. The checks](guide/03-the-checks.md) | Why you can sleep without reading every line |
| [4. When agents get stuck](guide/04-when-agents-get-stuck.md) | Limits, the kill switch, and fixing the factory |
| [5. Use it on your app](guide/05-use-it-on-your-app.md) | Setup, safety, and a build order for a real team |

Copy and fill in: [CLAUDE.md](templates/CLAUDE.md), [ticket](templates/ticket.md), [stuck agent review](templates/stuck-agent-review.md).

## What's in here

```
factory/     the line itself, plain Python, nothing to install
  agents.py    calls Claude Code, or replays the demo
  gates.py     the checks, no AI in this file
  pipeline.py  the stations and the merging
  prompts/     one short instruction page per agent
demo/        the tiny shop, its six reports and the recorded answers
guide/       five short pages
templates/   files to copy into your own project
```

Tests: `python3 -m unittest discover -s tests -t .`

## Credit

The idea and the shape of the line come from [software factory explained by a Senior Engineer](https://www.youtube.com/watch?v=WOhJflEz3mY) by theSeniorDev. The code, the graph and the words here are my own, and this project isn't connected to them.

[MIT license](LICENSE)

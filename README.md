<div align="center">

![Software Factory. Bug report in, tested fix out.](assets/banner.svg)

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-0d1020?style=for-the-badge)
![No dependencies](https://img.shields.io/badge/dependencies-none-0d1020?style=for-the-badge)
![Measured cost](https://img.shields.io/badge/cost-11%C2%A2%20per%20report-0d1020?style=for-the-badge)
![MIT](https://img.shields.io/badge/license-MIT-0d1020?style=for-the-badge)

**[Website](https://arafatomer66.github.io/software-factory/)** &nbsp;·&nbsp; **[Try it](#try-it-in-a-minute)** &nbsp;·&nbsp; **[How it works](#how-it-works)** &nbsp;·&nbsp; **[Set up your own](#set-up-your-own)** &nbsp;·&nbsp; **[Cut the cost](#cut-the-cost)** &nbsp;·&nbsp; **[Stay safe](#stay-safe)** &nbsp;·&nbsp; **[Guide](#the-guide)**

</div>

<br>

Bugs pile up because every one needs a person to read it, reproduce it, fix it, test it and ship it. A software factory hands that path to AI agents and puts strict checks around them. You set the rules and look at the changes that could really hurt.

This repo is a small one that runs, and a guide to building yours.

## Try it in a minute

Free and offline. You need Python 3.9+ and git.

```bash
git clone https://github.com/arafatomer66/software-factory.git
cd software-factory
python3 -m factory demo
```

<div align="center"><img src="assets/terminal.svg" alt="The demo running in a terminal, shortened" width="820"></div>

Six reports come in for a tiny shop:

| Report | What the factory does |
|---|---|
| Price shows $5.5 | First fix loses the dollar sign, a test catches it, the second fix ships by itself |
| Same thing, other words | Dropped as a duplicate |
| "Blue is nicer than green" | Dropped, not a bug |
| Coupon makes the total negative | Fixed, then waits for you because it touches prices |
| Double click charges twice | Fixed, checked against 1,000 click patterns, then waits for you |
| Tax is a cent too low | The agent goes wrong three different ways, so the factory stops and calls you |

The demo's agent answers are written by hand, mistakes included. The checks, git branches, merges and staging are real.

## How it works

![The agentic software factory](assets/factory.svg)

Three ideas hold it together:

1. **Agents guess, checks don't.** No change moves on until fixed checks pass. One of them makes sure the new test fails on the old code, so a test that proves nothing gets sent back.
2. **Damage decides who reviews.** A price label can ship by itself. Payment code waits for you.
3. **Fix the factory, not just the bug.** When an agent goes wrong, you add a rule or a check, so the same mistake gets caught next time.

## Set up your own

You need [Claude Code](https://code.claude.com/docs) installed and signed in, and an app in git with some tests. Python and Node have starter files.

**1. Add the starter files**

```bash
python3 -m factory init ~/code/myapp
```

This adds `factory.json` and `CLAUDE.md` to your app. It never replaces a file you already have.

**2. Tell agents how you work.** Fill in `CLAUDE.md`: your stack, where things go, what never to do. One page is enough. Every line you add saves you from saying it again.

**3. Decide what's risky.** In `factory.json`:

```jsonc
"blast_radius": [
  ["src/ui/*", "low"],         // first match wins
  ["src/pricing/*", "medium"],
  ["src/payments/*", "high"]
],
"default_radius": "high",      // anything you didn't list
"auto_merge": []               // start empty, so nothing ships without you
```

Check the test commands in the same file, then commit both files.

**4. Drop in a report.** One file each, for example `~/code/reports/001.json`:

```json
{ "source": "user", "text": "The coffee price says $5.5, it should say $5.50" }
```

**5. Run it**

```bash
python3 -m factory run --app ~/code/myapp --issues ~/code/reports
python3 -m factory status           # every ticket, what needs you, what it cost
python3 -m factory approve T-001    # release one you've read
python3 -m factory stop             # kill switch, and resume to go on
```

Each pull request is a page in `.factory/live/pull-requests/`, with the before and after, the review and the code. Your app isn't touched: the factory works on a copy and never pushes. When you like a result, pull it in yourself:

```bash
cd ~/code/myapp
git fetch /path/to/software-factory/.factory/live/main main
git merge FETCH_HEAD
```

<details>
<summary><b>Growing it for a real team</b></summary>
<br>

Go in this order. Agents come fifth on purpose, because without the checks they only make mistakes faster.

| Step | Add | Done when |
|---|---|---|
| 1 | A clear `CLAUDE.md` | A new teammate could follow it |
| 2 | Lint, types, duplicate and dead code checks | They pass on main today |
| 3 | End to end tests for the flows that make you money | They'd catch a broken checkout |
| 4 | One command that starts the app with safe data | It works on a clean machine |
| 5 | The implementer agent on small bugs | You merge most of its fixes as they are |
| 6 | The AI reviewer and before and after screenshots | It finds things you'd have flagged |
| 7 | Triage and tickets from Slack, Sentry or your support inbox | Nobody sorts bugs by hand |
| 8 | Auto merge for low risk changes only | You've skimmed 100 and would have merged 99 |

</details>

<details>
<summary><b>Using another language</b></summary>
<br>

Set `setup`, `tests`, `lint` and `regression` under `commands` in `factory.json`, and `regression_test` for where new tests go. The built in complexity, duplicate and dead code checks only read Python, so put your own tool in `lint`. For JavaScript and TypeScript, [fallow](https://github.com/fallow-rs/fallow) covers those three.

</details>

## Cut the cost

I ran the six demo reports twice with real agents on 27 December 2026, and only changed the models. Both runs ended the same way: one fix shipped, three waiting for approval, and two reports dropped. Every fix passed all checks on the first try.

<div align="center"><img src="assets/cost.svg" alt="Mixed models cost $0.68 and Opus for everything cost $1.06 for the same six reports" width="820"></div>

That's **$0.68 for six reports, about 11 cents each**, with a cheap model for sorting and a strong one for code. It's one run of each on a tiny app, so take the direction from it and not the exact number. Releasing the three waiting fixes adds a small QA call each. `status` shows the same breakdown for your own runs.

### Eight ways to spend less

| | Do this | Why it works | Here |
|---|---|---|---|
| 1 | **Use a cheap model for sorting** | Haiku 5.5 costs 40 times less per token than Opus 5.6 | `models` |
| 2 | **Drop junk first** | A duplicate stopped at triage never reaches the expensive agents | Built in |
| 3 | **Use plain code where you can** | Sorting by priority, risk levels and checks need no AI, so they cost no tokens | Built in |
| 4 | **Cap the attempts** | A stuck agent goes in circles until something stops it | `max_attempts` |
| 5 | **Cap each call** | One runaway call can't eat the day's budget | `--budget` |
| 6 | **Give agents fewer tools** | No shell, web or MCP servers means less text to read on every call | Built in |
| 7 | **Keep `CLAUDE.md` and tickets short** | Agents read them again and again | You |
| 8 | **Run few tests often, all tests nightly** | In the video, one full run of 950 tests costs about $1.50 on GitHub Actions | `smoke` |

Don't save on the implementer and the reviewer first. A weak fix costs you retries, and your own time is the most expensive part. Change one model at a time, run the same reports, and compare `status`.

### What will yours cost?

Prices on 27 December 2026, per million tokens:

| Model | Input | Output | Used here for |
|---|---:|---:|---|
| Haiku 5.5 (prompts up to 100,000 tokens) | $0.10 | $0.50 | Triage |
| Sonnet 5.6 | $2 | $10 | Tickets, QA |
| Opus 5.6 | $4 | $20 | Code, review |

Check the [current prices](https://platform.claude.com/docs/en/about-claude/pricing) before you plan a budget. If you use a Claude subscription, runs count against your plan's limits and these dollar figures aren't your bill. Your codebase is bigger than the demo shop, so expect to pay more per report. Run ten real ones, then multiply.

## Stay safe

- Agents can only read and edit files in their own copy. They have no shell and no web.
- They can't edit old tests, the rules or their own limits. The factory rejects the change.
- **Your tests still run code an agent wrote, on your machine.** For anything beyond the demo, run the factory in a container with no production keys.
- Never give agents real customer data.
- Keep payments, login, database changes and deletes with a person.

## The guide

| Page | |
|---|---|
| [1. The idea](guide/01-the-idea.md) | What changes when you build the factory and not the product |
| [2. The line](guide/02-the-line.md) | Every station, and where it is in the code |
| [3. The checks](guide/03-the-checks.md) | Why you can sleep without reading every line |
| [4. When agents get stuck](guide/04-when-agents-get-stuck.md) | Limits, the kill switch, and learning from failures |
| [5. Use it on your app](guide/05-use-it-on-your-app.md) | Every setting, and what to watch for |

Ready to copy: [CLAUDE.md](templates/CLAUDE.md) · [ticket](templates/ticket.md) · [stuck agent review](templates/stuck-agent-review.md)

<details>
<summary><b>What's in the repo</b></summary>
<br>

```
factory/       the line itself, plain Python, nothing to install
  agents.py      calls Claude Code, or replays the demo
  gates.py       the checks, no AI in this file
  pipeline.py    the stations, the merging and the cost report
  prompts/       one short instruction page per agent
demo/          the tiny shop, its six reports and the recorded answers
guide/         five short pages
templates/     starter files for your own app
assets/        the pictures, and the scripts that draw them
site/          the website source, built into docs/ by site/build.py
```

Run the tests with `python3 -m unittest discover -s tests -t .`

</details>

**What it doesn't do yet:** it builds one ticket at a time, reads reports from files and not from Slack or Sentry, shows before and after as text and not screenshots, and "production" is a branch on your machine.

## Credit

The idea and the shape of the line come from [software factory explained by a Senior Engineer](https://www.youtube.com/watch?v=WOhJflEz3mY) by theSeniorDev. The code, pictures and words here are my own, and this project isn't connected to them.

[MIT license](LICENSE)

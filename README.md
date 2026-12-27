<div align="center">

![Software Factory. How to set one up in your company.](assets/banner.svg)

**[বাংলা](bn/README.md)** &nbsp;·&nbsp; **[Website](https://arafatomer66.github.io/software-factory/)** &nbsp;·&nbsp; **[Are you ready?](guide/02-are-you-ready.md)** &nbsp;·&nbsp; **[Set it up](guide/07-set-it-up-on-github.md)** &nbsp;·&nbsp; **[90 day plan](guide/08-rollout-90-days.md)** &nbsp;·&nbsp; **[Cost](guide/09-cost-and-budget.md)** &nbsp;·&nbsp; **[Templates](#templates)**

</div>

<br>

A software factory is a line of AI agents that takes a bug report and turns it into a tested fix, with strict checks between every step. Your engineers stop writing each small fix. They run the line and approve the changes that could do damage.

**This is a guide to setting one up in your company:** who you need, what to buy or reuse, how to keep it safe, what it costs, and a 90 day plan with a clear point to stop if it isn't working.

## Where to start

| You are | Read first | Then |
|---|---|---|
| **CTO or head of engineering** | [The idea](guide/01-the-idea.md), 3 minutes | [Are you ready?](guide/02-are-you-ready.md) and [cost](guide/09-cost-and-budget.md) |
| **The engineer who'll build it** | [The line](guide/04-the-line.md) | [Set it up on GitHub](guide/07-set-it-up-on-github.md) |
| **Security or compliance** | [Risk and safety](guide/06-risk-and-safety.md) | [Risk policy](templates/risk-policy.md) |
| **Engineering manager** | [People](guide/03-people.md) | [90 day plan](guide/08-rollout-90-days.md) |

## The whole line

![The agentic software factory](assets/factory.svg)

Three ideas hold it together:

1. **Agents guess, checks don't.** Nothing moves on until fixed checks pass.
2. **Damage decides who approves.** A label can go through one reviewer. Payment code always gets a senior person.
3. **Fix the factory, not just the bug.** Every repeated mistake becomes a rule or a check, for every team.

## Setting it up, in short

| Weeks | What happens | You move on when |
|---|---|---|
| **1 to 3** | Measure today, write the rules, require the checks, agree the risks | Checks are required on `main` and the kill switch works |
| **4 to 7** | Agents fix small bugs you pick. People merge every one | 14 of the last 20 merged as they were, none undone |
| **8 to 11** | Add the AI reviewer and triage | Triage agrees with a person 9 times out of 10 |
| **12 to 13** | Compare with where you started | You decide: go wider, stay, or stop |

You need one product with tests people trust, a steady flow of small bugs, and **one senior engineer with half their time free**. If you don't have that person yet, wait.

Ready to copy into your repo, in [`examples/github`](examples/github):

| File | What it does |
|---|---|
| [`factory-checks.yml`](examples/github/factory-checks.yml) | Tests, protected files, and proof that a fix really fixes something. No AI |
| [`CODEOWNERS`](examples/github/CODEOWNERS) | Who has to approve what |
| [`factory-fix.yml`](examples/github/factory-fix.yml) | Builds a fix when a person adds a label |
| [`factory-review.yml`](examples/github/factory-review.yml) | A second agent reviews it |
| [`factory-triage.yml`](examples/github/factory-triage.yml) | Sorts new reports with read only access |

They're written for GitHub, Node and Claude Code. [The setup page](guide/07-set-it-up-on-github.md) covers other stacks, and what has and hasn't been tested.

## A real example

ShareDeal, an online shop in Dhaka, started building its backend with coding agents in September 2026. From its git history:

| | Before | After |
|---|---:|---:|
| Branches merged per 30 days | 9 | **254** |
| Automated tests | 2 | **7,333** |
| Pull requests that are fixes, by title | 15% | 16% |

It isn't a full factory, more branches isn't the same as more value, and review didn't keep up. [Read the whole story](guide/13-case-study.md), including what we'd do differently. I work there, so it isn't an independent report.

## What it costs

**People are the big cost, not tokens.** In the guide's example (made up numbers, 100 reports a month), the pilot only just pays for itself, and the owner's time costs 16 times more than the agents.

To keep the agent bill down, use a cheap model for sorting and a strong one for code. I ran six demo bugs both ways. Same result, 36% cheaper:

<div align="center"><img src="assets/cost.svg" alt="Mixed models cost $0.68 and Opus for everything cost $1.06 for the same six reports" width="780"></div>

That was one run of each on a tiny app. [Work out your own numbers](guide/09-cost-and-budget.md), or use the [calculator on the website](https://arafatomer66.github.io/software-factory/#cost).

## The guide

| | Page | What you'll know |
|---|---|---|
| **Decide** | [1. The idea](guide/01-the-idea.md) | What changes, and what it won't do |
| | [2. Are you ready?](guide/02-are-you-ready.md) | Eight questions, and what to fix first |
| | [3. People](guide/03-people.md) | The four jobs, and what to tell the team |
| **Design** | [4. The line](guide/04-the-line.md) | Every station, and the tools you already have for it |
| | [5. The checks](guide/05-the-checks.md) | What lets you sleep without reading every line |
| | [6. Risk and safety](guide/06-risk-and-safety.md) | What agents may touch, and answers for your security team |
| **Build** | [7. Set it up on GitHub](guide/07-set-it-up-on-github.md) | Eight steps, with files to copy |
| | [8. The 90 day plan](guide/08-rollout-90-days.md) | Phases, gates, and when to stop |
| **Run** | [9. Cost and budget](guide/09-cost-and-budget.md) | What you'll pay, and if it pays back |
| | [10. Measure it](guide/10-measure-it.md) | Six numbers that matter |
| | [11. When agents get stuck](guide/11-when-agents-get-stuck.md) | Limits, and a weekly habit |
| | [12. The working model](guide/12-the-working-model.md) | A small one to run and show people |
| **See** | [13. Case study: ShareDeal](guide/13-case-study.md) | Real before and after numbers, and what they don't prove |

## Templates

Copy, fill in, share:

[Readiness check](templates/readiness-check.md) · [Pilot plan](templates/pilot-plan.md) · [Risk policy](templates/risk-policy.md) · [Business case](templates/business-case.md) · [Scorecard](templates/scorecard.md) · [CLAUDE.md](templates/CLAUDE.md) · [Ticket](templates/ticket.md) · [Stuck agent review](templates/stuck-agent-review.md)

## Show it to your team

This repo includes a small working model. It's free, offline, and good for a ten minute demo. You need Python 3.9+ and git.

```bash
git clone https://github.com/arafatomer66/software-factory.git
cd software-factory
python3 -m factory demo
```

<div align="center"><img src="assets/terminal.svg" alt="The demo running in a terminal, shortened" width="780"></div>

The agents' answers in the demo are written by hand, mistakes included. The checks, branches and merges are real. It's a model for learning, [not something to install as your company's factory](guide/12-the-working-model.md).

## How far to trust this

The model comes from a team that runs one, and the setup steps come from the official docs. The time estimates and gates are my own starting points. ShareDeal uses parts of it, but nobody has yet run this exact plan in a company and reported back. If you do, please open an issue and say what was wrong.

## Credit

The idea and the shape of the line come from [software factory explained by a Senior Engineer](https://www.youtube.com/watch?v=WOhJflEz3mY) by theSeniorDev. The words, pictures and code here are my own, and this project isn't connected to them.

[MIT license](LICENSE)

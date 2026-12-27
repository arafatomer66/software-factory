# 13. Case study: ShareDeal

ShareDeal is an online shop in Dhaka where people buy in groups. In mid September 2026 its team started building the backend with coding agents. I work on it, so this is a report from the inside, not an independent one.

**It isn't a full factory.** People still pick the work and start each agent by hand. It shows what the middle of the line can do, and what goes missing without the rest.

## Before and after

One repo, counted from its git and pull request history on 27 December 2026.

| | Before | After |
|---|---:|---:|
| Period | 5 Apr to 31 Aug | 15 Sep to 27 Dec |
| Days | 148 | 103 |
| Pull requests merged | 66 | 980 |
| Of those, marked as made with an agent | 0 | 969 |
| Separate branches merged | 46 | 872 |
| **Branches merged per 30 days** | **9** | **254** |
| Files changed in a typical pull request | 10.5 | 7 |
| **Automated tests at the end** | **2** | **7,333** |
| Pull requests with "fix" or "bug" in the title | 15% | 16% |
| Pull requests that undo another | 0 | 2 |

The branch count is the fairest one. The 980 includes 89 pull requests that only moved finished work from staging to production, and the branch count leaves those out. A dozen or so commits went straight to the main branch and aren't counted. Neither are dependency bot updates.

## What this doesn't prove

- **It isn't 27 times more value.** A branch can be one line or a whole feature. Sales, customers and quality aren't measured here.
- **It isn't agents alone.** Different people worked on it in the two periods, and the company was pushing hard to launch new features.
- **The fix rate is only a hint.** It counts words in titles. It doesn't say how bad a bug was, or how many are still hidden.
- **We don't know the cost.** Nobody recorded the agent bill or the hours per fix from day one, so there's no payback number.

## What was in place

| Part of the line | At ShareDeal |
|---|---|
| Rules for agents | A `CLAUDE.md` from the first days, with the stack and what never to do |
| Implementer | Coding agents, each on its own branch |
| Checks | A test suite that grew with the features |
| Staging | Most changes go there first, not all |
| Production | A person says yes to each release |
| Triage, tickets, prioritizer | Done by people |
| Second person's review | **The weak spot.** Building got faster, reviewing didn't |

## What I'd tell another company

1. **Write tests from day one.** Going from 2 to 7,333 is what made this speed bearable. If you have two tests today, start there.
2. **Review becomes the bottleneck.** Require a second person on risky files before you speed up. We didn't, and that's the first thing to copy from this guide and not from us.
3. **Tests share the author's blind spots.** Agents wrote most of the tests and the code. Separate review rounds still found real problems that every test had passed.
4. **Measure before you start.** We can count branches because git remembers. Nobody can go back and count hours or dollars.

## What comes next

The parts we skipped: required review on risky files, a record of agent cost, and the [six numbers](10-measure-it.md) every month. When there are three months of those, this page gets a proper before and after.

Used this guide in your company? [Open an issue](https://github.com/arafatomer66/software-factory/issues) with your numbers, the bad ones too.

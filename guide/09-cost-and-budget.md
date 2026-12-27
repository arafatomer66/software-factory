# 9. Cost and budget

The tokens are usually the small part. The real cost is people: the owner's time, and the time to review.

## What you pay for

| Cost | How to estimate it |
|---|---|
| **Factory owner** | Half a senior salary in the pilot, less later |
| **Review time** | Pull requests a month × minutes each |
| **Agents** | Tickets × cost per ticket. Measure ten real ones |
| **CI minutes** | Your current CI bill, plus the extra pull requests |
| **Setup** | A few weeks of the owner's time, once |

For a feel of agent cost, two real numbers:

- Six bugs on the tiny demo shop in this repo cost **$0.68** in total. That's the floor. Real code is much bigger.
- For developers using Claude Code all day, Anthropic says companies [average about $13 per developer per active day](https://code.claude.com/docs/en/costs), or $150 to $250 a month.

## Does it pay back?

```
Hours saved   = fixes merged × (hours by hand − hours to review)
Money saved   = hours saved × hourly cost
Monthly cost  = agents + CI + owner's hours × hourly cost
Net           = money saved − monthly cost
```

An example with **made up numbers**: 100 reports a month, 50 end in a merged fix, 2.5 hours each by hand, 30 minutes to review, $40 an hour, $2 per report for agents and CI.

| | Pilot (owner 80 h) | Later (owner 30 h) |
|---|---:|---:|
| Hours saved | 100 | 100 |
| Money saved | $4,000 | $4,000 |
| Agents and CI | $200 | $200 |
| Owner's time | $3,200 | $1,200 |
| **Net a month** | **$600** | **$2,600** |

Two things to see here. The pilot barely pays for itself, so don't promise savings in the first 90 days. And the agents cost less than a tenth of the owner's time in the pilot, so a better owner beats a cheaper model.

Hours saved are only money if you use them for something. Say what the team will do with them.

## Cut the agent bill

I ran the same six demo bugs with two sets of models. The result was the same, and the mixed set cost 36% less.

![Mixed models cost $0.68 and Opus for everything cost $1.06 for the same six reports](../assets/cost.svg)

It's one run of each on a tiny app, so trust the direction and not the exact number.

1. **Use a cheap model for sorting and a strong one for code.** On 27 December 2026, Haiku 5.5 costs 40 times less per token than Opus 5.6. [Current prices](https://platform.claude.com/docs/en/about-claude/pricing).
2. **Drop duplicates and non bugs first.** They never reach the expensive steps.
3. **Use plain code where you can.** Priorities, risk levels and checks need no AI.
4. **Write clear tickets.** A vague one costs you three attempts.
5. **Keep `CLAUDE.md` short.** It's read on every run.
6. **Set limits.** Turns per run, minutes per job, dollars per month.
7. **Run the critical tests on every change and the full set at night.** The team in the video pays about $1.50 for each full run of 950 tests.

Don't start by saving on the model that writes or reviews code. Bad fixes cost review time, and that's your most expensive resource.

## Subscription or API key?

- **For the line itself, use an API key** owned by the company, in its own workspace with a spending limit. It keeps working when somebody leaves.
- **For developers at their desks,** compare seats and API usage on the [pricing page](https://claude.com/pricing).

Next: [Measure it](10-measure-it.md)

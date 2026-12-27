# 10. Measure it

Take these six numbers for the month before you start, then every month after. Your issue tracker and GitHub already have most of them.

| Number | How to get it | Good sign |
|---|---|---|
| **Time from report to fix** | Issue opened to change released, the middle value | Going down |
| **Merged as is** | Agent fixes merged with small edits or none, out of all it made | Going up |
| **Undone** | Released changes rolled back or fixed again within 14 days | No higher than before |
| **Review time** | Pull request opened to approved | Under a day |
| **Stuck** | Tickets that hit a limit and went to a person | Going down |
| **Cost per merged fix** | All agent and CI cost ÷ fixes merged | Steady or going down |

**Undone is the one that can stop everything.** If agent changes get undone more often than your team's own did, pause new work until you know why.

## Numbers to ignore

- **Lines of code.** More isn't better, and agents write a lot.
- **Pull requests opened.** Only the ones that ship and stay shipped count.
- **How much code is written by AI.** It says nothing about whether customers are better off.

Never use any of these to rank people. They'll start gaming the numbers, and you'll lose the only honest view you had.

## A monthly page for the boss

Six numbers, last month next to this month. One thing that went wrong and what you changed. One decision you need. The [scorecard](../templates/scorecard.md) has the layout.

If you use Claude Code, it can [send cost and usage](https://code.claude.com/docs/en/monitoring-usage) to the monitoring tools you already have.

Next: [When agents get stuck](11-when-agents-get-stuck.md)

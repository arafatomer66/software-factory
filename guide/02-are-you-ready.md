# 2. Is your company ready?

Answer these about one product, not the whole company. Do it with the lead engineer in the room.

| | Question | Yes / no |
|---|---|---|
| 1 | Can a new developer run the app and its tests in under an hour? | |
| 2 | Do tests run on every pull request, and do people trust them? | |
| 3 | Would those tests catch a broken login, checkout or payment? | |
| 4 | Is `main` protected, so nothing merges without passing checks? | |
| 5 | Can you undo a bad release in minutes? | |
| 6 | Do bugs land in one place, like GitHub Issues, Jira or Linear? | |
| 7 | Do you get at least 20 small bugs or fixes a month? | |
| 8 | Can one senior engineer give this half their time for 90 days? | |

**All eight:** start the [90 day plan](08-rollout-90-days.md).

**A no on 1 to 5:** fix that first. These are worth doing even if you never use an agent.

**A no on 6:** pick one place and move everything there. An afternoon.

**A no on 7:** you may not have enough repeat work for a whole line. Give developers a coding agent and stop there for now.

**A no on 8:** wait. A factory with no owner turns into a pile of half good pull requests.

## Which product goes first?

Choose one with good tests, a steady flow of small bugs, and an owner who wants this. Don't start with payments, with your oldest system, or with the team that's already late.

The full version to fill in is the [readiness check](../templates/readiness-check.md).

Next: [People](03-people.md)

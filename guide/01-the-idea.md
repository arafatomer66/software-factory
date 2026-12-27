# 1. The idea

Most software teams handle a bug the same way. Someone reports it, someone else sorts it, a developer reproduces it, fixes it, tests it, waits for review and ships it. A software factory gives most of those steps to AI agents and puts strict checks between them.

Your engineers stop writing every small fix. They build and look after the line that writes them.

## The one habit that matters

**When the output is bad, fix the factory and not just the code.**

Say an agent stores a list as a JSON string in your SQL database. You could fix that one column. Better, someone adds a rule to `CLAUDE.md` or a check that fails next time. Every future ticket gets the benefit, for every team.

## Who does what

| Agents | Your people |
|---|---|
| Sort reports and drop duplicates | Decide what's worth building |
| Reproduce bugs and write tickets | Set the architecture and the rules |
| Write the fix and its test | Review changes that could do real damage |
| First review, first round of QA | Work out why an agent got stuck, and fix the cause |

## What a company gets

- Small bugs stop waiting behind big projects.
- Engineers get time for the work they never reach, like the schema nobody dares touch.
- Your rules live in files that get applied every time, not in one senior person's head.

## What it won't do

- It won't decide what to build.
- It won't rescue a codebase with no tests. It'll break it faster.
- It won't replace your engineers. Someone has to own the rules, the checks and the hard cases, and that takes good judgment.

Next: [Is your company ready?](02-are-you-ready.md)

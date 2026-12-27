# 1. The idea

Normally you get a bug, you fix it, you test it, you ship it. In a factory, agents do those steps and you build the line they work on.

The one habit that changes everything: **when the output is bad, fix the factory and not just the code.**

Say an agent stores a list as a JSON string in your SQL database. You could fix that one column. Better, you add a rule to `CLAUDE.md`, or a check that fails the next time it happens. Now that mistake is gone for every future ticket.

## What agents do, what you do

| Agents | You |
|---|---|
| Sort reports and drop duplicates | Decide what's worth building |
| Reproduce bugs, write tickets | Set the rules and the architecture |
| Write the fix and its test | Review changes that can do real damage |
| First review, first round of QA | Work out why an agent got stuck |

## Three things to remember

1. **Agents guess, checks don't.** Surround every agent with checks that give the same answer every time.
2. **Review by damage, not by size.** One line in the payment code needs you. Forty lines in a settings page may not.
3. **Think two steps ahead.** The question isn't whether this pattern is fine here. It's what happens when agents copy it a hundred times.

## What it won't do

It won't tell you what to build, and it won't rescue a messy codebase. Agents work best in small modules with clear borders, same as people. If your tests are thin, start there.

Next: [The line](02-the-line.md)

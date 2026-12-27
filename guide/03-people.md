# 3. People

Tools take days to set up. Getting people to trust the line takes the rest of the 90 days.

## Four jobs

In a small company one person can hold two or three of these.

| Job | Who | What they do | Time in the pilot |
|---|---|---|---|
| **Sponsor** | CTO or head of engineering | Picks the goal, protects the time, decides go or stop | 1 hour a week |
| **Factory owner** | A senior engineer who likes tooling | Owns the rules, the checks and every stuck ticket | Half their week |
| **Reviewers** | Engineers on the pilot team | Read and merge agent work, flag repeat mistakes | A few hours a week |
| **Security contact** | Whoever says yes to new tools | Agrees what agents may see and touch | A few hours at the start |

The times are my estimates. Write down your own in week two.

The factory owner decides whether this works. Pick someone who writes good tests and asks why a mistake happened, and take other work off them.

## What changes by company size

| Size | A sensible setup |
|---|---|
| Up to 10 engineers | One owner, one repo, GitHub labels as the board. Skip the custom tools |
| 10 to 50 | One owner plus one reviewer per team. Share `CLAUDE.md` and workflows across repos |
| 50 and up | A small platform team owns the line. Product teams own their rules and their risk map |

## What to tell the team

Say it early and say it plainly:

- What agents will do, and what they'll never do.
- That a person is still responsible for everything that ships.
- What this means for jobs. If you don't know yet, say that. People will guess, and they'll guess worse.
- That nobody gets measured on how many agent pull requests they merge.

## Problems you'll probably see

| You hear | What to do |
|---|---|
| "I could've fixed that faster myself" | True for one bug. Show the month, not the ticket |
| "I'm just a reviewer now" | Cap the review queue. Give people the design work the line frees up |
| "It's all rubbish" | Ask for the three worst examples and fix the cause that week |
| Pull requests get merged without reading | Send fewer, make them smaller, and keep a person's name on each one |

Junior developers need extra thought. Small bugs are how people learn a codebase, so keep some for them, and let them review agent work alongside a senior.

Next: [The line](04-the-line.md)

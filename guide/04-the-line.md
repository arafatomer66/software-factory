# 4. The line

Each station does one job and hands over something the next one can check. You probably own most of the tools already.

![The agentic software factory](../assets/factory.svg)

| Station | What it does | Use what you have | Who owns it |
|---|---|---|---|
| **Reports** | Everything lands in one place | GitHub Issues, Jira, Linear, Sentry, Slack, your help desk | Support |
| **1. Triage agent** | Real, duplicate, or not a bug | Coding agent with read only access | Factory owner |
| **2. Refinement agent** | A short ticket with exact results to test | Same agent, plus a browser tool to reproduce it | Product |
| **3. Prioritizer** | What goes next, what needs a person | Labels and simple rules, no AI needed | Product |
| **4. Implementer agent** | A fix and a test on its own branch | Claude Code or another coding agent | Factory owner |
| **5. Quality pipeline** | Pass, or a list of problems | Your CI: GitHub Actions, GitLab CI, Jenkins | Factory owner |
| **6. Pull request** | One small change with proof | GitHub, GitLab, Bitbucket | Reviewers |
| **7. AI reviewer** | Looks for what tests can't see | A second agent that starts fresh | Factory owner |
| **Risk check** | Decides who has to approve | Code owners and branch protection | Security contact |
| **8. Staging** | Critical tests on the merged code | Your staging environment | Platform |
| **9. QA agent** | Uses the feature like a customer | Agent with a browser, on staging only | QA |
| **10. Production** | Ships it, and can undo it | Your normal release | Platform |

Build it from the middle out. Stations 4 to 6 give you value on their own. Add 7 next, then 1 to 3, and leave 9 for last.

## Blast radius

That's how much can break if a change is wrong. It decides who has to approve, and it should come from **the files that changed**, not from what an agent says about them.

| Level | Usually | Who approves |
|---|---|---|
| Low | Text, styling, one screen | One reviewer. Later, maybe nobody |
| Medium | Business rules, shared components, an API | The team that owns the code |
| High | Payments, login, database, permissions, personal data | Two people, one of them senior |

Anything you forgot to list counts as high. Your list goes in the [risk policy](../templates/risk-policy.md).

## Four things worth copying

- **The reviewer starts fresh.** It never sees how the fix was made, so it can't be talked into the same mistake.
- **One branch per ticket.** Half finished work never touches another ticket.
- **Main only moves after the checks pass.** A failed change leaves it exactly as it was.
- **There's a kill switch.** One setting stops the whole line, and everyone on call knows where it is.

Next: [The checks](05-the-checks.md)

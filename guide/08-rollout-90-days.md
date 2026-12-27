# 8. The 90 day plan

One product, one team, one owner. Every phase ends with a gate. If you don't pass it, stay where you are. A slow start costs you little, and a fast one can cost you the team's trust.

| Phase | Weeks | Agents do | People do |
|---|---|---|---|
| **1. Get ready** | 1 to 3 | Nothing | Baseline, rules, checks, risk policy |
| **2. First fixes** | 4 to 7 | Fix small bugs you pick | Choose, review and merge every one |
| **3. Fill the line** | 8 to 11 | Also triage, tickets and first review | Approve tickets, review by risk |
| **4. Decide** | 12 to 13 | Keep running | Compare with the baseline, then go or stop |

## Phase 1: Get ready

- Do the [readiness check](02-are-you-ready.md) and choose the product.
- Measure last month: how many small bugs, how long each took, how many came back. Without this you can't prove anything later.
- Write `CLAUDE.md` and the [risk policy](../templates/risk-policy.md).
- Put the checks on every pull request, for people too.
- Tell the team what's coming.

**Gate:** checks have been required on `main` for a week, and the kill switch works.

## Phase 2: First fixes

- Start with bugs that have a clear right answer. Not payments, not login.
- Two or three a day at most, so people really read them.
- Hold the [weekly 30 minutes](11-when-agents-get-stuck.md#make-it-a-weekly-habit) from the first week.
- Note why each rejected fix was rejected.

**Gate:** out of the last 20 fixes, at least 14 merged with small edits or none, and none had to be undone.

## Phase 3: Fill the line

- Add the AI reviewer, then triage.
- Take in reports from support and error tracking.
- Let the volume grow only as fast as reviewers can keep up.
- Bring in a second reviewer from another team. They'll need to run this next.

**Gate:** triage agrees with a person 9 times out of 10, and pull requests get a review within a day.

## Phase 4: Decide

- Fill in the [scorecard](../templates/scorecard.md) and the [business case](../templates/business-case.md) with real numbers.
- Ask the team if they'd want to go back. Their answer matters as much as the money.
- Choose one: roll out to a second team, stay at this size, or stop.

Stopping is a fine result. You keep the tests, the rules and the protected branch.

## After that

- **Second team:** copy the workflows and the policy. Let them write their own `CLAUDE.md` and risk map.
- **Auto merge:** only for low risk files, and only after 100 low risk fixes in a row where you'd have merged at least 99 as they were.
- **More teams:** two at a time, so the factory owner can keep up.

The gates and timings are my starting points, not industry numbers. Set your own before you begin and write them in the [pilot plan](../templates/pilot-plan.md), so nobody moves the line afterwards.

Next: [Cost and budget](09-cost-and-budget.md)

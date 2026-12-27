# 3. The checks

This is the most important part. If the checks are weak, a faster factory only ships bugs faster.

| Check | What it catches | In a web project |
|---|---|---|
| Protected files | An agent editing old tests or the rules to get a pass | Same idea, plus code owners |
| Complexity | Functions nobody can follow | ESLint, fallow |
| Duplicates | The same function written again under a new name | fallow |
| Dead code | Things left behind after a change | fallow |
| All tests | Broken features | Playwright, Cypress |
| **Proof of the fix** | A test that proves nothing | Run the new test on the old code |
| Before and after | A fix that changes something it shouldn't | Screenshots on each pull request |
| Rules proof | A payment rule that breaks in a rare order of events | TLA+, property tests |

## Proof of the fix

Agents love writing tests that pass no matter what. So the new test runs twice. It must **fail on the old code** and **pass on the new code**. If it passes on both, the change goes back.

It isn't perfect. A test that fails on the old code for a silly reason, like a missing import, still counts. That's one of the things the reviewer looks for.

## Rules proof

Some rules must never break, like "nobody pays twice within 5 seconds". A normal test tries one example. `demo/app/rules/check_payments.py` tries all 1,000 ways that two users can make three clicks with five different gaps.

That's a real proof for those cases and nothing beyond them. TLA+ does the same kind of thing for a model of a much bigger system.

## Unit tests or end to end tests?

The video says end to end tests, because code changes so fast that small unit tests aren't worth the tokens. I'd say start with end to end tests for login, checkout and payment, then add one regression test for each bug you fix. That's what this factory asks for.

Keep a small critical set for every release and run the full set at night. Big test runs cost money.

Next: [When agents get stuck](04-when-agents-get-stuck.md)

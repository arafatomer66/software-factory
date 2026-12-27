# 5. The checks

This is the most important part, and where most of your setup time should go. If the checks are weak, a faster factory only ships bugs faster.

Use checks that give the same answer every time. An agent reviewing an agent helps, but it's a second opinion, not a gate.

| Check | What it catches | Tools to look at |
|---|---|---|
| Protected files | An agent editing old tests or the rules to get a pass | Code owners, and the job in our [starter workflow](../examples/github/factory-checks.yml) |
| Lint and types | Simple mistakes | ESLint and TypeScript, Ruff and mypy, PHPStan |
| Complexity, duplicates, dead code | Mess that slows down people and agents | fallow for JavaScript and TypeScript, SonarQube for many languages |
| End to end tests | Broken features | Playwright, Cypress |
| Secrets and packages | A leaked key, a risky new dependency | Gitleaks, Dependabot, Semgrep |
| **Proof of the fix** | A test that proves nothing | Run the new test on the old code |
| Before and after | A fix that changes something it shouldn't | Screenshots on each pull request |
| Rules proof | A payment rule that breaks in a rare order of events | TLA+, property tests |

## Proof of the fix

Agents love writing tests that pass no matter what. So the new test runs twice. It must **fail on the old code** and **pass on the new code**. If it passes on both, the change goes back.

It isn't perfect. A test that fails on the old code for a silly reason, like a missing import, still counts. That's one of the things the reviewer looks for.

## Rules proof

Some rules must never break, like "nobody pays twice within 5 seconds". A normal test tries one example. [Our example](../demo/app/rules/check_payments.py) tries all 1,000 ways that two users can make three clicks with five different gaps.

That's a real proof for those cases and nothing beyond them. TLA+ does the same kind of thing for a model of a much bigger system.

## Unit tests or end to end tests?

The video says end to end tests, because code changes so fast that small unit tests aren't worth the tokens. I'd say start with end to end tests for login, checkout and payment, then ask for one regression test with every bug fix.

Keep a small critical set for every release and run the full set at night. Big test runs cost money.

## Order to add them

1. Your current tests, required on every pull request.
2. Lint and types.
3. Protected files and code owners.
4. End to end tests for the three flows you'd hate to break.
5. Proof of the fix.
6. Duplicates, dead code and complexity, for changed files only at first. An old codebase will fail everywhere otherwise.

Next: [Risk and safety](06-risk-and-safety.md)

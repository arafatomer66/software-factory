# Risk policy for AI agents

**Applies to:**  **Owner:**  **Agreed with security on:**  **Next review:**

## Who approves what

| Level | Files and areas | Who approves | Can it merge by itself? |
|---|---|---|---|
| Low | | One reviewer | No, until ______ |
| Medium | | Owning team | Never |
| High | Payments, login, permissions, personal data, database | Two people, one senior | Never |

Anything not listed is high.

## Agents may

- Read the code in these repos:
- Push to branches named:
- Run these commands:

## Agents may never

- See production keys or real customer data
- Reach production
- Change old tests, this policy, or the checks
- Approve or merge a change

## Limits

| Tries per ticket | Turns per run | Minutes per job | Dollars per month |
|---|---|---|---|
| 3 | | | |

## If something goes wrong

1. **Stop the line:** set `FACTORY_ON` to `false`. People who can do this:
2. **Undo the change:**
3. **Tell:**
4. **Before we restart:** the cause is written down and one check or rule has changed.

# 11. When agents get stuck

It happens with every model. The agent fixes one thing, breaks another, goes back, and burns your budget in a circle. You need hard limits.

- **Attempts.** Three failed tries, then it goes to a person. The team in the video also stops at 100 agent turns.
- **Money.** A spending limit for each run and for each month.
- **Time.** A timeout on every job.
- **Kill switch.** One setting that stops new work.

## How they get stuck

You'll see the same few patterns:

1. A test that passes whether or not the bug is fixed.
2. A new helper that copies something you already have.
3. An old test changed to make the problem go away.
4. Two fixes that keep undoing each other.

The first three are caught by checks in the [working model](12-the-working-model.md), and you can watch it happen in the demo. The fourth is why you need the limits.

## What the factory owner does next

Don't just fix the bug. Ask why the agent couldn't:

- Was something missing from `CLAUDE.md`?
- Was the ticket vague, or really two tickets?
- Is that part of the code too tangled for anybody?
- Could a check have said it sooner, or more clearly?

Then change one thing in the factory. The [stuck agent review](../templates/stuck-agent-review.md) takes ten minutes.

## Make it a weekly habit

Thirty minutes, same time every week, with the factory owner and one reviewer:

1. Look at every stuck ticket and every fix that was undone.
2. Pick the one cause that came up most.
3. Change one thing: a rule, a check, or the code itself.
4. Next week, see if it worked.

If the same file keeps coming up, stop patching it. That's usually a design problem, and it's the kind of work your engineers now have time for.

Next: [The working model](12-the-working-model.md)

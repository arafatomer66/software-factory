# 4. When agents get stuck

It happens with every model. The agent fixes one thing, breaks another, goes back, and burns your budget in a circle. You need hard limits.

- **Attempts.** Three tries, then it goes to a person. Set `max_attempts` in `factory.json`.
- **Money.** Each agent call has a dollar limit. Set it with `--budget`.
- **Time.** Agent calls and checks have a timeout.
- **Kill switch.** `python3 -m factory stop` lets the current call finish and starts nothing new.

## See it happen

Run the demo and look at T-006. The bug is simple, the tax is a cent too low, and the recorded agent still fails three ways:

1. It writes a test that also passes on the old code.
2. It adds a new helper and never uses it.
3. It edits an old test to make the problem go away.

Each one is caught by a different check, then the ticket lands on your desk.

## What you do next

Don't just fix the bug. Ask why the agent couldn't:

- Was something missing from `CLAUDE.md`?
- Was the ticket vague, or really two tickets?
- Is that part of the code too tangled for anybody?
- Could a check have said it sooner, or more clearly?

Then change one thing in the factory. The [stuck agent review](../templates/stuck-agent-review.md) takes ten minutes.

## Watch for clusters

`python3 -m factory status` shows which files change most. If the same file keeps coming up, stop patching it. That's usually a design problem, and it's the kind of work you now have time for.

Next: [Use it on your app](05-use-it-on-your-app.md)

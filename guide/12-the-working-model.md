# 12. The working model

This repo has a small factory you can run on a laptop. It's there to **show your team how the parts fit**, not to install as your company's factory. For that, use [Set it up on GitHub](07-set-it-up-on-github.md).

Good uses for it:

- A ten minute demo for your team or your boss. `python3 -m factory demo` is free and offline.
- Reading how a check works before you write your own. [`gates.py`](../factory/gates.py) is short.
- A trial on one real repo before you connect anything, using a copy of the code.

## Try it on a real repo

```bash
python3 -m factory init ~/code/myapp        # adds factory.json and CLAUDE.md
# fill both in, commit them, and put reports in a folder as 001.json, 002.json
python3 -m factory run --app ~/code/myapp --issues ~/code/reports
python3 -m factory status
python3 -m factory approve T-001
```

It needs [Claude Code](https://code.claude.com/docs) signed in, and uses your plan or API credit. A report looks like this:

```json
{ "source": "user", "text": "The coffee price says $5.5, it should say $5.50" }
```

## Settings

These are in `factory.json`:

| Setting | What it does |
|---|---|
| `source_dir` | Where your code lives. The Python checks look here |
| `blast_radius` | File patterns and their risk. The first match wins |
| `default_radius` | Risk for every file you didn't list. Keep it `high` |
| `auto_merge` | Risk levels that ship without you. Start with `[]`, so nothing does |
| `protected` | Files agents may not change |
| `max_attempts` | Tries before a person takes over |
| `max_complexity` | How tangled one function may get |
| `models` | Which model does which job |
| `regression_test` | Where the new test for each ticket goes |

And under `commands`, where only `tests` and `regression` are required:

| Command | When it runs |
|---|---|
| `setup` | Every time a new copy of the code is made, for example `npm install` |
| `lint` | On every attempt |
| `tests` | On every attempt, and on staging |
| `regression` | On the new test, against old and new code. Use `{file}` or `{module}` for its name |
| `smoke` | On staging |
| `rules` | On high risk changes |
| `preview` | Before and after, and for the QA agent to look at |

The complexity, duplicate and dead code checks only read Python. Dead code is matched by name, so functions a framework calls for you (routes, for example) will look unused. Set `source_dir` to a folder without those, or change `static_problems` in `gates.py`.

## Stay safe

- It works on a copy, removes the git remote and never pushes. Released changes sit on the copy's `main`, and you decide how they get back to your repo.
- Agents can only read and edit files. They get no shell, web or MCP servers.
- **But your tests run code an agent wrote, on your machine.** For anything beyond the demo, run the whole factory in a container with no production keys.
- Never give agents real customer data. Take a few heavy users, remove names and emails, and swap their text for filler of the same length.

## What it leaves out

It builds one ticket at a time, reads reports from files, shows before and after as text, and "production" is a branch on your machine. It's been run on the demo shop with real agents, not yet on a big codebase.

Next: [Case study](13-case-study.md)

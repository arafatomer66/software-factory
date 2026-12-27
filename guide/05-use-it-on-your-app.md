# 5. Use it on your app

## Set it up

The five steps are in the [README](../README.md#set-up-your-own). These are the settings in `factory.json`:

| Setting | What it does |
|---|---|
| `source_dir` | Where your code lives. The Python checks look here |
| `blast_radius` | File patterns and their risk. The first match wins |
| `default_radius` | Risk for every file you didn't list. Keep it `high` |
| `auto_merge` | Risk levels that ship without you. Start with `[]` |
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

## A build order for a real team

1. A clear `CLAUDE.md`.
2. The checks: lint, types, duplicates, dead code.
3. End to end tests for the few flows that make you money.
4. One command that starts the whole app with safe data.
5. An implementer agent on small bugs. You merge everything.
6. The AI reviewer, and before and after screenshots.
7. Triage and refinement, connected to where your reports come in.
8. Auto merge, last, and only for low blast radius.

Agents come fifth on purpose. Without the checks they only make mistakes faster.

Keep payments, login, database changes and anything that deletes data with a person.

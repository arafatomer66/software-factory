# 5. Use it on your app

## Set it up

1. Copy [`templates/CLAUDE.md`](../templates/CLAUDE.md) into your app and fill it in.
2. Copy [`demo/app/factory.json`](../demo/app/factory.json) and change it for your project:
   - `source_dir`: where your code lives
   - `commands`: how to run your tests, your rules and a preview
   - `blast_radius`: which files are safe and which are not. The first match wins.
   - `auto_merge`: set it to `[]` to start, so nothing ships without you
3. Put each report in a folder as `001.json`, with a `source` and a `text`.
4. Run it:

```bash
python3 -m factory --workspace .factory/myapp run --app ~/code/myapp --issues ~/code/myapp-issues
```

The built in complexity, duplicate and dead code checks only read Python, and the new test must be a Python file. For another language you'd change `gates.py` to call your own tools.

Dead code is matched by name, so frameworks that call your functions for you (routes, for example) will look unused. Adjust that check first.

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

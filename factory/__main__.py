"""Command line: python3 -m factory demo | init | run | status | approve | stop | resume"""
import argparse
import functools
import json
import shutil
import sys
from pathlib import Path

from factory.agents import ClaudeAgents, ReplayAgents
from factory.pipeline import Factory, Stopped

ROOT = Path(__file__).resolve().parent.parent
say = functools.partial(print, flush=True)  # show progress live, also when piped to a file


def parse():
    parser = argparse.ArgumentParser(prog="python3 -m factory", description="A small software factory.")
    parser.add_argument("--workspace", help="where the copy of the app lives (default .factory/live)")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("demo", help="offline run with recorded agents, starts fresh every time")
    commands.add_parser("init", help="add starter files to your app").add_argument("app")
    run = commands.add_parser("run", help="run with real Claude agents, uses your plan or API credit")
    run.add_argument("--app", default=str(ROOT / "demo/app"), help="folder with a factory.json")
    run.add_argument("--issues", default=str(ROOT / "demo/issues"), help="folder of issue files")
    run.add_argument("--budget", type=float, default=1.0, help="most dollars one agent call may use")
    commands.add_parser("status", help="every ticket and what needs a human")
    commands.add_parser("approve", help="release a reviewed ticket").add_argument("ticket")
    commands.add_parser("stop", help="kill switch: nothing new starts")
    commands.add_parser("resume", help="turn the kill switch off")
    return parser.parse_args()


def demo():
    from demo.replay import SCRIPT
    workspace = ROOT / ".factory/demo"
    shutil.rmtree(workspace, ignore_errors=True)
    factory = Factory(workspace, ReplayAgents(SCRIPT), say)
    factory.setup(ROOT / "demo/app")
    print("The recorded agents get to work\n")
    factory.run(ROOT / "demo/issues")
    print("\nYou, the engineer, read pull request T-005 and approve it\n")
    factory.approve("T-005")
    print(f"\n{factory.report()}\n\nPull requests to read: {workspace / 'pull-requests'}")


def init(app):
    """Add factory.json and CLAUDE.md to an app. Never replaces a file."""
    app = Path(app).expanduser()
    if not app.is_dir():
        sys.exit(f"{app} isn't a folder")
    kind = "node" if (app / "package.json").exists() else "python"
    config = json.loads((ROOT / f"templates/factory.{kind}.json").read_text())
    config["source_dir"] = next((d for d in ("src", "app", "lib", app.name) if (app / d).is_dir()), ".")
    for name, text in (("factory.json", json.dumps(config, indent=2) + "\n"),
                       ("CLAUDE.md", (ROOT / "templates/CLAUDE.md").read_text())):
        if (app / name).exists():
            print(f"Kept your {name}")
        else:
            (app / name).write_text(text)
            print(f"Added {name}, a {kind} starter" if name == "factory.json" else f"Added {name}, fill it in")
    print("Next: check both files, commit them, then run the factory with --app")


def main():
    args = parse()
    if args.command == "demo":
        return demo()
    if args.command == "init":
        return init(args.app)
    workspace = Path(args.workspace or ROOT / ".factory/live")
    factory = Factory(workspace, ClaudeAgents(getattr(args, "budget", 1.0)), say)
    if args.command == "run":
        factory.setup(args.app)
        factory.run(args.issues)
        print(f"\n{factory.report()}")
    elif not factory.main.exists():
        sys.exit(f"Nothing in {workspace} yet. Start with: python3 -m factory run")
    elif args.command == "approve":
        factory.approve(args.ticket)
    elif args.command == "stop":
        factory.stop_file.touch()
        print("Kill switch on. The current agent call finishes, then the line stops.")
    elif args.command == "resume":
        factory.stop_file.unlink(missing_ok=True)
        print("Kill switch off. Run again to continue.")
    else:
        print(factory.report())


if __name__ == "__main__":
    try:
        main()
    except Stopped as reason:
        sys.exit(f"Stopped: {reason}")

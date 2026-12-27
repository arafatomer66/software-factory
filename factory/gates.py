"""The quality checks. No AI in this file: same code in, same answer out."""
import ast
import copy
import fnmatch
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

LEVELS = ["low", "medium", "high"]
BRANCHES = (ast.If, ast.For, ast.While, ast.ExceptHandler, ast.IfExp, ast.comprehension, ast.Assert)
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)


def run_command(command, cwd, timeout=300, **values):
    """Returns (passed, output)."""
    values = {"python": sys.executable, **values}
    command = [part.format(**values) for part in command]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    try:
        done = subprocess.run(command, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return False, f"timed out after {timeout} seconds"
    return done.returncode == 0, (done.stdout + done.stderr).strip()


def blast_radius(paths, config):
    """The highest level among the changed files. A file no rule covers gets the default."""
    def level(path):
        for pattern, value in config["blast_radius"]:
            if fnmatch.fnmatch(path, pattern):
                return value
        return config["default_radius"]
    return max((level(p) for p in paths), key=LEVELS.index, default=config["default_radius"])


def protected_changes(paths, allowed, config):
    return [p for p in paths if p != allowed and any(fnmatch.fnmatch(p, rule) for rule in config["protected"])]


def complexity(function):
    extra = sum(len(n.values) - 1 for n in ast.walk(function) if isinstance(n, ast.BoolOp))
    return 1 + extra + sum(isinstance(n, BRANCHES) for n in ast.walk(function))


def fingerprint(function):
    """The body with names and docstring removed, so a renamed copy still matches."""
    body = copy.deepcopy(function)
    if ast.get_docstring(body) is not None:
        body.body = body.body[1:]
    names = {}
    for node in ast.walk(body):
        if isinstance(node, ast.Name):
            node.id = names.setdefault(node.id, f"v{len(names)}")
        elif isinstance(node, ast.arg):
            node.arg = names.setdefault(node.arg, f"v{len(names)}")
    return ast.dump(ast.Module(body=body.body, type_ignores=[])), ast.dump(body.args)


def static_problems(root, config):
    """Syntax, complexity, duplicate and dead functions. Python only, other files are skipped."""
    problems, functions, used = [], [], Counter()
    for file in sorted((Path(root) / config["source_dir"]).rglob("*.py")):
        name = file.relative_to(root).as_posix()
        try:
            tree = ast.parse(file.read_text())
        except SyntaxError as error:
            problems.append(f"{name}:{error.lineno}: syntax error, {error.msg}")
            continue
        functions += [(name, node) for node in ast.walk(tree) if isinstance(node, FUNCTIONS)]
        used.update(n.id for n in ast.walk(tree) if isinstance(n, ast.Name))
        used.update(n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute))
    seen = {}
    for name, node in functions:
        where = f"{name}:{node.lineno}: {node.name}"
        if complexity(node) > config["max_complexity"]:
            problems.append(f"{where} is too complex ({complexity(node)}, limit {config['max_complexity']})")
        if not used[node.name] and not node.name.startswith("__"):
            problems.append(f"{where} is never used, delete it")
        first = seen.setdefault(fingerprint(node), where)
        if first != where:
            problems.append(f"{where} is a copy of {first}")
    return problems


def check_branch(tree, main, paths, regression, config):
    """Every check a change must pass before it can become a pull request. Returns the problems."""
    commands = config["commands"]
    source = [p for p in paths if p != regression]
    if not source:
        return ["no source file changed"]
    touched = protected_changes(paths, regression, config)
    if touched:
        return [f"protected file changed, undo it: {p}" for p in touched]
    problems = static_problems(tree, config)
    if "lint" in commands:
        clean, output = run_command(commands["lint"], tree)
        problems += [] if clean else [f"lint failed:\n{output}"]
    passed, output = run_command(commands["tests"], tree)
    if not passed:
        problems.append(f"tests failed:\n{output}")
    return problems + proof_problems(tree, main, regression, commands["regression"])


def proof_problems(tree, main, regression, command):
    """The new test has to fail on the old code and pass on the new code."""
    test = Path(tree) / regression
    if not test.exists():
        return [f"missing {regression}, a test that shows the bug"]
    names = {"file": regression, "module": regression.rsplit(".", 1)[0].replace("/", ".")}
    passed, output = run_command(command, tree, **names)
    if not passed:
        return [f"{regression} fails on your fix:\n{output}"]
    copy_on_main = Path(main) / regression
    copy_on_main.parent.mkdir(parents=True, exist_ok=True)
    copy_on_main.write_text(test.read_text())
    try:
        passed_before, _ = run_command(command, main, **names)
    finally:
        copy_on_main.unlink()
    return [f"{regression} also passes on the old code, so it doesn't prove the bug"] if passed_before else []

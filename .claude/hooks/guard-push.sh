#!/usr/bin/env bash
# PreToolUse hook: block force pushes and pushes to main. Exit 2 refuses the command.
# A guard against mistakes, not a security boundary.
exec python3 -I -c '
import json, re, shlex, subprocess, sys

data = json.load(sys.stdin)
command = data.get("tool_input", {}).get("command", "")
cwd = data.get("cwd") or "."

def refuse(reason):
    print("Blocked: " + reason + ". Push a feature branch and open a pull request.", file=sys.stderr)
    sys.exit(2)

for part in re.split(r"&&|\|\||[;|&\n]", command):
    try:
        words = shlex.split(part)
    except ValueError:
        words = part.split()
    if "git" not in words:
        continue
    rest = words[words.index("git") + 1:]
    repo = cwd
    while rest and rest[0].startswith("-"):
        option = rest.pop(0)
        if option in ("-C", "-c") and rest:
            value = rest.pop(0)
            if option == "-C":
                repo = value if value.startswith("/") else cwd + "/" + value
    if not rest or rest[0] != "push":
        continue
    args = rest[1:]
    for a in args:
        if a.startswith("--force") or re.match(r"^-[a-zA-Z]*f", a) or a.startswith("+"):
            refuse("force push")
        if a in ("--all", "--mirror"):
            refuse(a + " can push main")
    refs = [a for a in args if not a.startswith("-")][1:]
    for ref in refs:
        if ref.split(":")[-1] in ("main", "refs/heads/main"):
            refuse("push to main")
    if not refs or "HEAD" in refs:
        branch = subprocess.run(["git", "-C", repo, "branch", "--show-current"],
                                capture_output=True, text=True).stdout.strip()
        if branch == "main":
            refuse("push while on main")
'

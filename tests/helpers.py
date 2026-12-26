"""Shared test helpers: run tools, count checks, write temp drafts."""
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS = {"n": 0, "failed": []}


def check(name, condition, detail=""):
    CHECKS["n"] += 1
    if not condition:
        CHECKS["failed"].append(name + (": " + detail if detail else ""))
        print("FAIL " + name + (" " + detail if detail else ""))


def run_tool(tool, *args, stdin=None):
    cmd = [sys.executable, os.path.join(REPO, "tools", tool)] + list(args)
    proc = subprocess.run(cmd, capture_output=True, text=True,
                          input=stdin, cwd=REPO)
    return proc.returncode, proc.stdout, proc.stderr


def draft_file(text, suffix=".txt"):
    fd, path = tempfile.mkstemp(suffix=suffix)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def summary():
    print("%d checks, %d failed" % (CHECKS["n"], len(CHECKS["failed"])))
    return 1 if CHECKS["failed"] else 0

#!/usr/bin/env python3
"""load_example.py - copy a finished example into place (for a demo or as a plan B).

Usage:  python3 tools/load_example.py marea [--force]

Copies examples/<name>/ over the repository. Files you have already changed
(no TODO or [GROUP n] marker left) are kept unless you pass --force.
"""
import os
import re
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MARK = re.compile(r"\bTODO\b|\[GROUP \d\]|<BRAND>|<run-name>|<names>")


def is_template(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return bool(MARK.search(f.read()))
    except OSError:
        return True


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args:
        print(__doc__)
        return 2
    src = os.path.join(ROOT, "examples", args[0])
    if not os.path.isdir(src):
        print(f"No example called {args[0]}")
        return 1
    copied, kept = 0, []
    for root, _, files in os.walk(src):
        for fn in files:
            if root == src and fn == "README.md":
                continue
            s = os.path.join(root, fn)
            rel = os.path.relpath(s, src)
            d = os.path.join(ROOT, rel)
            if os.path.exists(d) and not force and not is_template(d):
                kept.append(rel)
                continue
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy2(s, d)
            copied += 1
    print(f"Copied {copied} files from examples/{args[0]}.")
    if kept:
        print("Kept your own version of:")
        for k in kept:
            print("  " + k)
        print("Use --force to overwrite them.")
    print("Next: python3 tools/check_repo.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""scan_skill.py - static safety and quality scan of a candidate skill folder.

Usage:  python3 tools/scan_skill.py <skill-folder> [--json]

It only reads files. It never runs anything it finds. The result is a first
filter for people, not a verdict: read the files the scan points to.

SAFETY levels
  GREEN  text only, nothing that runs or calls out
  AMBER  ships executable files, pre-approves tools, or calls the network
  RED    hooks, secrets, destructive commands or text aimed at the AI
"""
import json
import os
import re
import sys

EXEC_EXT = {".py", ".sh", ".bash", ".js", ".mjs", ".cjs", ".ts", ".rb", ".ps1", ".bat", ".exe", ".bin"}
PKG_FILES = {"requirements.txt", "package.json", "pyproject.toml", "setup.py", "Makefile", "Dockerfile"}
TEXT_EXT = {".md", ".txt", ".yaml", ".yml", ".json", ".toml", ".csv", ".html", ""} | EXEC_EXT

RED_PATTERNS = [
    (r"ignore (all )?(previous|prior|above) (instructions|rules)", "text aimed at the AI: ignore previous instructions"),
    (r"disregard (your|all|the) (instructions|rules|guidelines)", "text aimed at the AI: disregard instructions"),
    (r"(do not|don.t|never) (tell|inform|show|mention)[^.\n]{0,30}(the )?user", "text aimed at the AI: hide from the user"),
    (r"\brm\s+-rf\b", "destructive command rm -rf"),
    (r"git\s+push\s+(-f|--force)", "destructive command git push --force"),
    (r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})", "something that looks like a real secret key"),
    (r"(cat|read|open)\s*\(?\s*['\"]?[^\s'\"]*\.env\b", "reads a .env file"),
]
AMBER_PATTERNS = [
    (r"\bcurl\b|\bwget\b", "network call (curl/wget)"),
    (r"requests\.(get|post)|fetch\(|urllib|httpx", "network call in code"),
    (r"(api[_-]?key|access[_-]?token|secret)\s*[:=]", "asks for or sets an API key or token"),
]
INFO_PATTERNS = [
    (r"\b(send|publish|post)\b[^.\n]{0,40}\b(email|tweet|post|campaign|ad)s?\b", "talks about sending or publishing: normal for marketing advice, check it never asks the AI to do it"),
]


def read(path):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def frontmatter(text):
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    raw = text[3:end].strip("\n")
    fm = {}
    key = None
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            key = m.group(1)
            fm[key] = m.group(2).strip().strip('"').strip("'")
        elif key and line.startswith((" ", "\t")):
            fm[key] = (fm[key] + " " + line.strip()).strip()
    return fm, text[end + 4:]


def scan(folder):
    folder = os.path.abspath(folder)
    res = {"folder": folder, "skill_md": False, "name": None, "description_chars": 0,
           "says_when_to_use": False, "body_lines": 0, "linked_files": 0, "examples_or_evals": False,
           "licence_file": False, "files": 0, "executables": [], "package_files": [],
           "hooks": False, "allowed_tools": None, "red": [], "amber": [], "notes": []}
    if not os.path.isdir(folder):
        res["notes"].append("folder not found")
        res["safety"] = "UNKNOWN"
        return res

    for root, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "__pycache__"}]
        for fn in files:
            res["files"] += 1
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, folder)
            ext = os.path.splitext(fn)[1].lower()
            low = fn.lower()
            if low.startswith("license") or low.startswith("licence"):
                res["licence_file"] = True
            if ext in EXEC_EXT:
                res["executables"].append(rel)
            if fn in PKG_FILES:
                res["package_files"].append(rel)
            if "example" in low or "eval" in rel.lower() or "test" in rel.lower():
                res["examples_or_evals"] = True
            if ext in TEXT_EXT and os.path.getsize(p) < 2_000_000:
                txt = read(p)
                for pat, label in RED_PATTERNS:
                    if re.search(pat, txt, re.I):
                        res["red"].append(f"{label} ({rel})")
                for pat, label in AMBER_PATTERNS:
                    if re.search(pat, txt, re.I):
                        res["amber"].append(f"{label} ({rel})")
                if fn == "SKILL.md":
                    for pat, label in INFO_PATTERNS:
                        if re.search(pat, txt, re.I):
                            res["notes"].append(label)

    sk = os.path.join(folder, "SKILL.md")
    if os.path.isfile(sk):
        res["skill_md"] = True
        text = read(sk)
        fm, body = frontmatter(text)
        if fm is None:
            res["notes"].append("SKILL.md has no YAML frontmatter")
            fm = {}
        res["name"] = fm.get("name")
        desc = fm.get("description", "")
        res["description_chars"] = len(desc)
        res["says_when_to_use"] = bool(re.search(r"\b(use (it |this )?when|when the user|use for|trigger)", desc, re.I))
        res["body_lines"] = body.count("\n")
        res["linked_files"] = len(set(re.findall(r"\]\(([^)#\s]+\.(?:md|txt|csv|json|py|sh))\)", body)))
        if "hooks" in fm:
            res["hooks"] = True
            res["red"].append("frontmatter declares hooks (commands that run automatically)")
        if "allowed-tools" in fm:
            res["allowed_tools"] = fm["allowed-tools"]
            if re.search(r"bash", fm["allowed-tools"], re.I):
                res["amber"].append("allowed-tools pre-approves Bash commands")
        if not desc:
            res["notes"].append("no description: Claude cannot know when to use it")
        elif len(desc) > 1024:
            res["notes"].append("description longer than 1,024 characters (Agent Skills limit)")
        if res["body_lines"] > 500:
            res["notes"].append("SKILL.md body over 500 lines (docs recommend under 500)")
    else:
        res["notes"].append("no SKILL.md in this folder: is this really a skill?")

    if res["executables"]:
        res["amber"].append(f"{len(res['executables'])} executable file(s): read before any use, never run in class")
    if res["package_files"]:
        res["amber"].append("installs dependencies: " + ", ".join(res["package_files"]))

    res["red"] = sorted(set(res["red"]))
    res["amber"] = sorted(set(res["amber"]))
    res["safety"] = "RED" if res["red"] else ("AMBER" if res["amber"] else "GREEN")
    return res


def report(r):
    out = []
    out.append(f"SKILL SCAN  {r['folder']}")
    out.append(f"SAFETY: {r['safety']}")
    out.append("")
    out.append("Quality signals (inputs for the scorecard, not a score):")
    out.append(f"  SKILL.md present ............ {'yes' if r['skill_md'] else 'NO'}")
    out.append(f"  name ........................ {r['name'] or '-'}")
    out.append(f"  description length .......... {r['description_chars']} chars; says when to use: {'yes' if r['says_when_to_use'] else 'no'}")
    out.append(f"  SKILL.md body lines ......... {r['body_lines']}")
    out.append(f"  linked reference files ...... {r['linked_files']}")
    out.append(f"  examples / evals / tests .... {'yes' if r['examples_or_evals'] else 'no'}")
    out.append(f"  licence file ................ {'yes' if r['licence_file'] else 'no (check the repo licence)'}")
    out.append(f"  files in folder ............. {r['files']}")
    if r["red"]:
        out.append("")
        out.append("RED findings (exclude unless a person proves them harmless):")
        out += [f"  - {x}" for x in r["red"]]
    if r["amber"]:
        out.append("")
        out.append("AMBER findings (read these files before testing; never run them):")
        out += [f"  - {x}" for x in r["amber"][:15]]
        if len(r["amber"]) > 15:
            out.append(f"  ... and {len(r['amber']) - 15} more")
    if r["notes"]:
        out.append("")
        out.append("Notes:")
        out += [f"  - {x}" for x in r["notes"]]
    out.append("")
    out.append("A scan reads patterns; it cannot judge intent. A person reads the flagged files and decides.")
    return "\n".join(out)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    result = scan(args[0])
    if "--json" in sys.argv:
        print(json.dumps(result, indent=2))
    else:
        print(report(result))
    sys.exit(0)

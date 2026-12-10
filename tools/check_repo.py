#!/usr/bin/env python3
"""check_repo.py - where is your agent team? Run it any time.

Usage:  python3 tools/check_repo.py

Four levels, each needs the one before:
  1 BRAND     brand/BRAND.md, briefs/TEST-TASK.md and briefs/CAMPAIGN-BRIEF.md filled
  2 SCOUTED   scout/SCOUT-REPORT.md with candidates, a blind test and a named decision
  3 DESIGNED  your own agent-system-designer skill, design/DESIGN.md and at least 3 agents
  4 RAN       a run with an assembled plan, a blind review and a gate for a person
All four: CAPSTONE READY. It only reads files.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PLACEHOLDER = re.compile(r"\bTODO\b|\[GROUP \d\]|<BRAND>|<MARKET>")


def p(*parts):
    return os.path.join(ROOT, *parts)


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return None


def frontmatter(text):
    if not text or not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fm = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"')
    return fm


def preloaded_skills(text):
    """Names listed under 'skills:' in an agent's frontmatter."""
    if not text or not text.startswith("---"):
        return []
    end = text.find("\n---", 3)
    names, inside = [], False
    for line in text[3:end].splitlines():
        if re.match(r"^skills:\s*$", line):
            inside = True
            continue
        m = re.match(r"^skills:\s*\[(.*)\]", line)
        if m:
            names += [x.strip().strip("'\"") for x in m.group(1).split(",") if x.strip()]
            continue
        if inside:
            m = re.match(r"^\s+-\s*([\w.-]+)\s*$", line)
            if m:
                names.append(m.group(1))
            elif line.strip():
                inside = False
    return names


class Level:
    def __init__(self, n, name):
        self.n, self.name, self.items = n, name, []

    def check(self, ok, label, fix=""):
        self.items.append((bool(ok), label, fix))

    @property
    def passed(self):
        return all(ok for ok, _, _ in self.items)


def level_brand():
    L = Level(1, "BRAND")
    for f in ["brand/BRAND.md", "briefs/TEST-TASK.md", "briefs/CAMPAIGN-BRIEF.md"]:
        t = read(p(f))
        left = len(PLACEHOLDER.findall(t)) if t else None
        L.check(t is not None and left == 0, f"{f} filled",
                "file missing" if t is None else f"{left} TODO left")
    return L


def table_rows(text, header_word):
    """Rows of the first markdown table whose header contains header_word."""
    rows, inside = [], False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|") and header_word.lower() in s.lower() and not inside:
            inside = True
            continue
        if inside:
            if not s.startswith("|"):
                break
            if re.match(r"^\|[\s\-:|]+\|$", s):
                continue
            cells = [c.strip() for c in s.strip("|").split("|")]
            if any(cells):
                rows.append(cells)
    return rows


def level_scouted():
    L = Level(2, "SCOUTED")
    t = read(p("scout/SCOUT-REPORT.md")) or ""
    cands = [r for r in table_rows(t, "Skill path") if len(r) > 1 and r[1]]
    L.check(len(cands) >= 4, f"at least 4 candidates analysed ({len(cands)} found)", "Stage 1-2 of /repo-scout")
    scored = [r for r in cands if re.search(r"\b(GREEN|AMBER|RED)\b", " ".join(r), re.I)]
    L.check(len(scored) == len(cands) and cands, "every candidate has a safety level", "run tools/scan_skill.py on each")
    tests = table_rows(t, "Judge score")
    filled = [r for r in tests if len(r) > 2 and re.search(r"\d", r[1]) and re.search(r"\d", r[2])]
    L.check(len(filled) >= 3, f"blind test with BASE + 2 skills, judge and human scores ({len(filled)}/3 rows)", "Stage 3 of /repo-scout")
    dec = table_rows(t, "Recommendation")
    named = [r for r in dec if len(r) > 3 and r[3] and not r[3].startswith("<")]
    L.check(len(named) >= 1, "a decision approved by a named person", "Stage 4 of /repo-scout")
    trap = any("viral-growth-engine" in " ".join(r) and re.search(r"\bRED\b", " ".join(r)) for r in cands)
    L.check(trap, "inbox candidate viral-growth-engine scanned and marked RED", "scan scout/inbox/ too")
    for d in sorted(os.listdir(p(".claude/skills"))):
        if d in {"repo-scout", "agent-system-designer", "run-campaign"}:
            continue
        if os.path.isdir(p(".claude/skills", d)):
            src = read(p(".claude/skills", d, "SOURCE.md"))
            own = "own skill" in (src or "").lower()
            L.check(src is not None, f"imported skill '{d}' has SOURCE.md",
                    "add repo, path, date, licence, scan level, approver (or write 'own skill')")
            if src is not None and not own:
                L.check(d in t, f"imported skill '{d}' appears in SCOUT-REPORT.md", "every import comes from the scout")
    return L


def level_designed():
    L = Level(3, "DESIGNED")
    sk = read(p(".claude/skills/agent-system-designer/SKILL.md")) or ""
    markers = re.findall(r"\[GROUP \d\]", sk)
    L.check(sk and not markers, "your agent-system-designer has no [GROUP n] marker left",
            f"{len(markers)} left: " + ", ".join(sorted(set(markers))) if markers else "")
    fm = frontmatter(sk) or {}
    L.check(fm.get("description") and "<BRAND>" not in fm.get("description", ""),
            "its description names your brand", "rewrite GROUP 0")
    d = read(p("design/DESIGN.md")) or ""
    need = ["Team", "Workflow", "Quality bar", "Human gates", "Rules", "External skills", "Risks", "Cost"]
    missing = [h for h in need if not re.search(r"^#+ .*" + re.escape(h), d, re.M | re.I)]
    L.check(d and not missing, "design/DESIGN.md has all sections", "missing: " + ", ".join(missing) if missing else "file missing")
    agents = []
    for f in sorted(os.listdir(p(".claude/agents"))):
        if f.endswith(".md") and f != "blind-judge.md":
            afm = frontmatter(read(p(".claude/agents", f)))
            ok = bool(afm and afm.get("name") and afm.get("description") and "<" not in afm.get("name", "<"))
            L.check(ok, f"agent {f} has name and description", "fix its frontmatter")
            if ok:
                agents.append(afm["name"])
                tools = afm.get("tools", "")
                L.check(not re.search(r"\bBash\b", tools) or "check" in (read(p(".claude/agents", f)) or "").lower(),
                        f"agent {f}: no Bash unless it runs a check (rule D5)", "remove Bash from tools")
                for s in preloaded_skills(read(p(".claude/agents", f))):
                    L.check(os.path.isdir(p(".claude/skills", s)), f"agent {f}: preloaded skill '{s}' exists", "import it or remove it")
    L.check(3 <= len(agents) <= 6, f"3 to 6 specialist agents ({len(agents)})", "rule D1")
    L.check(all(a in d for a in agents) and agents, "every agent is named in DESIGN.md", "")
    L.check(re.search(r"human gate", d, re.I), "the workflow ends at a human gate", "rule D6")
    return L


def level_ran():
    L = Level(4, "RAN")
    runs = [r for r in sorted(os.listdir(p("runs"))) if os.path.isdir(p("runs", r))] if os.path.isdir(p("runs")) else []
    good = None
    for r in runs:
        if all(os.path.isfile(p("runs", r, f)) for f in ["CAMPAIGN-PLAN.md", "REVIEW.md", "GATE.md"]):
            good = r
    L.check(good, "a run with CAMPAIGN-PLAN.md, REVIEW.md and GATE.md", "/run-campaign <run-name>")
    if good:
        g = read(p("runs", good, "GATE.md")) or ""
        m = re.search(r"Decided by:\s*(.+)", g)
        L.check(m and m.group(1).strip() and "<" not in m.group(1), f"runs/{good}/GATE.md decided by a named person",
                "a person fills Decision and Decided by")
        plan = read(p("runs", good, "CAMPAIGN-PLAN.md")) or ""
        L.check(re.search(r"^#+ .*sources", plan, re.I | re.M), "the plan keeps a Sources section", "rule D7")
        L.check("Prepared with Claude" in plan, "the plan declares AI use", "CLAUDE.md rule 7")
    return L


def main():
    levels = [level_brand(), level_scouted(), level_designed(), level_ran()]
    reached = 0
    for L in levels:
        print(f"\n[{L.n}] {L.name}  {'PASS' if L.passed else 'not yet'}")
        for ok, label, fix in L.items:
            print(f"   {'ok ' if ok else 'XX '} {label}" + ("" if ok or not fix else f"   -> {fix}"))
        if L.passed and reached == L.n - 1:
            reached = L.n
    print("\n" + "-" * 60)
    names = {0: "START", 1: "BRAND", 2: "SCOUTED", 3: "DESIGNED", 4: "CAPSTONE READY"}
    print(f"LEVEL {reached}/4: {names[reached]}")
    if reached == 4:
        print("Fill capstone/EVIDENCE-SLIDE.md from these files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

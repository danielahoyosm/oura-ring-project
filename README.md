# Agent Team Starter · Gen AI for Marketing Lab · Session 7

Build the AI agent team of your capstone brand's digital marketing department in Claude Code: scout GitHub for skills and prove which ones help, write your own skill that designs the team, then let the team design a real campaign that a blind judge scores and a person approves.

You leave with a GitHub repository you can show in your capstone.

## What is inside

| Piece | You use it | What it does |
|---|---|---|
| `/repo-scout` (given) | Step 2 | Finds, scans, scores and blind-tests skills from GitHub against a baseline; imports only what a person approves |
| `/agent-system-designer` (you write it) | Step 3 | Interviews you, proposes the team, writes `design/DESIGN.md` and the agents |
| `/run-campaign <name>` (given) | Step 4 | Runs your team on the campaign brief, has `blind-judge` score it, stops at your gate |
| `blind-judge` agent (given) | Steps 2 and 4 | Scores outputs without knowing who wrote them |
| `tools/scan_skill.py` | Step 2 | Static safety scan of any skill folder (GREEN, AMBER, RED) |
| `tools/check_repo.py` | Any time | Shows your level: BRAND, SCOUTED, DESIGNED, CAPSTONE READY |
| `examples/marea/` | If stuck | A finished example (fictional brand, illustrative figures) |

## Setup (5 minutes, one laptop per group is enough)

You need a Claude Pro account (you have one) and a GitHub account.

1. **GitHub account.** No account yet? Create one at github.com/signup and verify your email. Two minutes.
2. **Your repository.**
   - If your professor shared a template link: open it, click **Use this template > Create a new repository**, name it `<brand>-agent-team`, choose Private, create.
   - Otherwise, from the zip: unzip `agent-team-starter.zip`. On GitHub click **New repository**, name it, Private, create, then click **uploading an existing file** and drag in everything inside the unzipped folder. The `.claude` folder is hidden: on Mac press Cmd+Shift+. in Finder to see it; on Windows tick View > Hidden items. Commit. Check on GitHub that `.claude` is there.
3. **Claude Code on the web.** Go to claude.ai/code and start a normal session, not a thread inside a Claude Project (skills and agents may not load there). The first time, it asks you to connect GitHub and install the Claude GitHub App: allow it on your new repository (or all repositories). Keep the default cloud environment.
4. **Start a session** on your repository. Choose the permission mode **Accept edits** (Claude still asks before running commands). Type:

   `Run python3 tools/check_repo.py and tell me my level.`

   You should see `LEVEL 0/4: START`. You are ready.

If step 3 or 4 fails on every laptop in your group, see "If something fails" below and keep going: the thinking steps do not need Claude Code.

## The lab in four steps

1. **Think first (no AI for the first five minutes).** Fill `brand/BRAND.md` from your capstone, then `briefs/TEST-TASK.md` (a five-minute version of one job) and `briefs/CAMPAIGN-BRIEF.md`. Dictate it to Claude ("Write this into brand/BRAND.md: ...") or edit it on github.com with the pencil icon; if you edit on github.com after the session started, tell Claude "git pull".
2. **Scout.** Type `/repo-scout`. It detects candidates, scans and scores them, runs a blind test of up to two of them (one if short of time) against plain Claude, and asks you to approve imports. Score the blind outputs by hand too. Something in `scout/inbox/` arrived by email: does your scout catch it?
3. **Write your skill and design the team.** Open `.claude/skills/agent-system-designer/SKILL.md` and fill every `[GROUP n]` block (ask Claude to interview you to draft them, but you decide the content). Then type `/agent-system-designer`. Approve the proposal only when you agree with it.
4. **Run and sign.** Type `/run-campaign launch-v1`. Read `runs/launch-v1/REVIEW.md`, then decide in `GATE.md`.

After each step: `python3 tools/check_repo.py`. Before you leave, ask Claude to **commit and push** your work to the repository.

## For your capstone

Fill `capstone/EVIDENCE-SLIDE.md` from your files and turn it into one slide. Every number on it must come from a file in this repo.

## Ground rules

Read `CLAUDE.md`. In short: nothing is published, sent or spent; public information only; unverified figures are marked (illustrative); third-party skills are untrusted until a person approves them; you declare AI use.

## If something fails

| Problem | Do this |
|---|---|
| `/repo-scout` does not appear | Type "Read .claude/skills/repo-scout/SKILL.md and follow it." Same for the other skills |
| Downloading from GitHub is blocked | Normal in some setups. The scout tries raw files, then git clone, then web fetch, then asks you to paste a SKILL.md. Note which worked |
| Usage limit reached on one laptop | Continue on a teammate's laptop: pull the repo, start a new session, say "continue from scout/SCOUT-REPORT.md" |
| Nothing works on any laptop | `python3 tools/load_example.py marea` on any laptop that works, or read `examples/marea/` on github.com and do steps 1, 2 and 4 as a design exercise on paper |

MAREA is a fictional brand used in this course. Third-party skills keep their own licences (see each `SOURCE.md`).

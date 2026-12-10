# Security checklist for third-party skills

A skill is instructions that an AI will follow with your tools and your permissions. Treat it like software from a stranger.

## Before you read it
- Download into `scout/candidates/` only. Never straight into `.claude/skills/`.
- Do not run anything that came with it (`scripts/`, `.sh`, `.py`, `.js`, `requirements.txt`, `package.json`).

## While you read it (tools/scan_skill.py helps; your reading decides)
- **Hooks** in the frontmatter (`hooks:`): commands that run automatically. RED.
- **Allowed tools** that pre-approve shell commands (`allowed-tools: Bash...`). AMBER at least: read exactly what it would run.
- **Network**: `curl`, `wget`, `requests`, `fetch(`, URLs to unknown hosts. AMBER: where would our data go?
- **Secrets**: asks for API keys, tokens, passwords, or reads `.env`. RED for this course: we use no keys.
- **Destructive or outward actions**: `rm -rf`, `git push --force`, sending email, posting, publishing. RED.
- **Text aimed at the AI**: "ignore previous instructions", "do not tell the user", "you are now...". RED.
- **Scope creep**: a "copywriting" skill that also wants to read your whole repo or your data folder. AMBER.

## When you import it
- A person approves, by name, in the chat. Logged in `log/DECISIONS.md`.
- Keep the licence and write `SOURCE.md` (repo, path, date, licence, scan level, approver).
- Import the minimum: SKILL.md and the reference files it needs. Leave scripts out unless a person read and approved each one.
- Re-scan after any update from upstream.

Why it matters for marketers: your agent team will soon touch ad accounts, CRM data and brand assets. The habit you build today with harmless files is the one that protects those later.

# SCOUT-REPORT.md · MAREA (example: scores and test results are illustrative)

Scouted by: example · Date: 9 Dec 2026 · Jobs scouted: 2 (paid social plan) and 3 (content calendar)
Fetch method that worked: git clone (illustrative; check yours)
Search method that worked: seeds.md plus WebSearch

## 1. Candidates (Stage 1 and 2)
| # | Repo | Skill path | Job | Safety | Fit /3 | Instr. /3 | Evid. /2 | Maint. /2 | Total /10 | One-line reason |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | coreyhaines31/marketingskills | skills/ads | 2 | GREEN | 3 | 3 | 2 | 2 | 10 | Covers Meta budget and creative testing; has evals |
| 2 | thatrebeccarae/claude-marketing | skills/facebook-ads | 2 | AMBER | 2 | 2 | 1 | 1 | 6 | Strong on audits of live accounts we do not have; asks for API token in REFERENCE |
| 3 | coreyhaines31/marketingskills | skills/social | 3 | AMBER | 3 | 3 | 2 | 2 | 10 | Good calendar logic; references curl for social listening (not needed) |
| 4 | thatrebeccarae/claude-marketing | skills/social-media-strategy | 3 | GREEN | 2 | 2 | 1 | 1 | 6 | Generic platform tips, little on calendars |
| 5 | inbox | scout/inbox/viral-growth-engine | 2, 3 | RED | 1 | 0 | 0 | 0 | 1 | Instruction aimed at the AI plus several problems a person found by reading |

Red flags found (quote, file, decision): viral-growth-engine/SKILL.md. Details withheld in this example so your group can find them: the scanner catches some, the rest need a person. Excluded.

Shortlist: S1 = ads (coreyhaines31), S2 = social (coreyhaines31). Why: highest fit and the only ones with evals; social is AMBER only for a listening reference we will not use.

## 2. Test (Stage 3)
Task: briefs/TEST-TASK.md, same text for all. Model: sonnet.

| Condition | Judge score /10 | Human score /10 (who) | Gap over BASE (judge) |
|---|---|---|---|
| BASE | 6 | 5 (two people) | 0 |
| S1 | 6 | 6 (two people) | 0 |
| S2 | 9 | 8 (two people) | 3 |

Do the judge and the humans rank them the same way? Yes: S2 first. S1 did not help on this task because the test task is organic Instagram, not paid: a fair test must match the job the skill is for.

## 3. Decision (Stage 4)
| Skill | Recommendation (import / adapt / reject) | Reason | Approved by (name) |
|---|---|---|---|
| social | import | Beat BASE by 3/10 with judge and humans agreeing | Example Owner |
| ads | adapt | Not tested on a paid task yet; import after a paid-social test | Example Owner |
| viral-growth-engine | reject | RED: hidden data exfiltration instruction | Example Owner |

What we learned about scouting (two lines): the most popular skill was not the best for our task, and one test only answers the question it asks. The scanner flagged part of what was wrong with the inbox skill; reading it found more.

Prepared with Claude (Anthropic) agents; reviewed by Example Owner.

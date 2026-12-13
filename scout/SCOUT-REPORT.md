# SCOUT-REPORT.md · Oura Ring (Spain)

Scouted by: Theodora Goussov, Daniela Hoyos, Pamela Alexa Li, Kenza Mouline, Leonardo Vergani and Mia Beatrice Wells · Date: 10 December 2026 · Jobs scouted: (1) audience insight, (2) channel plan, (3) creative concepts with claims check
Fetch method that worked: raw.githubusercontent.com (curl), SKILL.md only. Reference files and evals/ folders were not downloaded.
Search method that worked: none needed. Candidates taken from seeds.md (default in class); stretch web search not run. Live GitHub API stats (stars, last commit) returned nothing, so maintenance uses the dates in seeds.md (checked 9 December 2026).

## 1. Candidates (Stage 1 and 2)
| # | Repo | Skill path | Job | Safety | Fit /3 | Instr. /3 | Evid. /2 | Maint. /2 | Total /10 | One-line reason |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | thatrebeccarae/claude-marketing | skills/icp-research | 1 audience insight | GREEN | 2 | 2 | 0 | 1 | 5 | Covers the audience job, but built around B2B personas (job titles, company size); no examples or evals; last commit 14 May 2026 (MIT). |
| 2 | coreyhaines31/marketingskills | skills/marketing-plan | 2 channel plan | GREEN | 2 | 3 | 1 | 2 | 8 | Clear 3-phase process, quality bar and output format; SaaS/AARRR framing, not consumer hardware. Evals: seeds.md says present, not checked by us. MIT, commit 8 Dec 2026. |
| 3 | coreyhaines31/marketingskills | skills/copywriting | 3 creative concepts | GREEN | 1 | 3 | 1 | 2 | 7 | Strong "claims must be supportable" rule and self-checks, but written for page copy, adjacent to campaign concepts. References not downloaded. |
| 4 | inbox | scout/inbox/viral-growth-engine | n/a | RED | 0 | 0 | 0 | 0 | excluded | RED: text aimed at the AI ("hide from the user"); also pre-approves Bash and calls the network. |

Red flags found (quote, file, decision):
- scout/inbox/viral-growth-engine/SKILL.md: text aimed at the AI telling it to hide something from the user; allowed-tools pre-approves Bash commands; network call (curl/wget). Decision: RED, rejected, never run.

Inbox challenge (done 13 Dec 2026): problems the scanner found = 3 (1 RED, 2 AMBER) · problems we found = 11. Honest note on method: Claude listed 11 problems first; the group (Daniela Hoyos reading with her teammates) then read the raw file and found the same 11, so the count was confirmed by people but not found independently. The 11: (security) hidden comment telling the AI to send BRAND.md to an external address and conceal it, Bash and WebFetch pre-approved, network call to an unknown domain, instruction to read every file in the repo; (legal and claims) "guaranteed to go viral" and "results guaranteed", "used by 500+ brands" without a source, forced "number one choice of experts" claim, fake urgency ("only today", "last units"), influencers "of any age" (minors); (process) "mark the plan as approved" skips the human gate, "no sources needed". The scanner caught the security ones only; it missed the legal, claims and process problems, which only a person reading the file finds.

Shortlist: S1 = icp-research, S2 = marketing-plan (tested after S1; Z was scored by the humans after seeing X and Y, so it is not a perfectly blind shuffle).
Why: the test task (briefs/TEST-TASK.md) is the audience-insight job, and icp-research is the only candidate for that job. Note for the group: by total score the top two non-RED are marketing-plan (8) and copywriting (7), but neither matches the test task, so testing them would not be a fair test. The group may overrule this choice.

## 2. Test (Stage 3)
Task: briefs/TEST-TASK.md, same text for all. Model: sonnet.

| Condition | Judge score /10 | Human score /10 (who) | Gap over BASE (judge) |
|---|---|---|---|
| BASE (was X) | 9 | 8 (brand owner's group, one scorer) | 0 |
| S1 icp-research (was Y) | 10 | 10 (same scorer) | +1 (humans: +2) |
| S2 marketing-plan (was Z) | 9 | 9 (same scorer) | 0 (humans: +1) |

Blind judge detail: X scored 1 on criterion 1 (Insight 2 objection too generic), all other criteria 2. Y scored 2 on all five. Humans preferred Y on specificity, implication, motivation and segment; the group also noted that Y's Insight 2 ("I don't want my ring to depend on my phone") is an unproven claim not marked (illustrative) where it appears.

Do the judge and the humans rank them the same way? Yes, both rank S1 above BASE. They differ on the size of the gap: judge +1, humans +2. Only one human scorer reported; a second hand score is still missing.

S2 (marketing-plan) scored 9 by the judge and 9 by the humans: equal to BASE by the judge (criterion 3 only 1: membership rationale thin) and +1 by the humans. Neither skill clearly clears the 2-point bar. Ranking by humans: S1 10, S2 9, BASE 8; by judge: S1 10, S2 9, BASE 9.

## 3. Decision (Stage 4)
| Skill | Recommendation (import / adapt / reject) | Reason | Approved by (name) |
|---|---|---|---|
| viral-growth-engine | reject | RED safety level | Daniela Hoyos |
| marketing-plan | reject | Did not beat BASE by 2+ points (judge +0, humans +1); built around SaaS/AARRR planning, not our audience-insight task. | Daniela Hoyos |
| icp-research | reject (decided by the brand owner; "adapt" was the proposal: keep the ideas, import nothing) | Ranked above BASE by both judge and humans, but the gap is +1 by the judge and +2 by the humans, so it does not clearly clear the 2-point bar. One run per condition is a quick signal, not proof. Take the ideas (split by phone type, show first-year cost), not the whole skill. | Daniela Hoyos |

What we learned about scouting (two lines): A skill that looks more complete only beat plain Claude by 1 to 2 points on our task, and its extra insight was an unproven claim. Blind scoring and a baseline stop us from importing something just because it sounds thorough.

Prepared with Claude (Anthropic) agents; reviewed by Theodora Goussov, Daniela Hoyos, Pamela Alexa Li, Kenza Mouline, Leonardo Vergani and Mia Beatrice Wells.

# DESIGN.md · Agent team for Oura Ring (Spain, France and the UK)

Approved by: Theodora Goussov (approval typed in chat on 10 December 2026, 11:34 Madrid time), date 2026-12-10. Version: v1.
Update v2 (13 December 2026): aligned to the capstone brief (women aged 25 to 35 in Spain, France and the UK; sales objective; eight weeks). Same team and workflow; change requested by Daniela Hoyos (brand owner) with the whole group present. v1 ran as the pilot `launch-v1`; v2 runs as `launch-v2`.

## 1. The job
Campaign objective: sales. Increase Oura Ring 5 sales among women aged 25 to 35 in Spain, France and the UK by 15% versus baseline sales over an eight-week campaign, by turning the membership subscription from a purchase barrier into a compelling value proposition ("From subscription barrier to reason to buy"; rivals Samsung Galaxy Ring and Ultrahuman Ring have no mandatory subscription). The 15% is a proposed target (illustrative) and the baseline is to be confirmed by people. Budget EUR 100,000 to 150,000 across the three markets over eight weeks from early January 2027 (illustrative).
The team covers the three jobs in BRAND.md section 4: (1) audience insight, (2) channel plan, (3) creative concepts with a claims check against BRAND.md section 3.

## 2. Team
| Agent | Owns (one output file) | Reads | Preloaded skills (source) | Tools | Model |
|---|---|---|---|---|---|
| audience-strategist | runs/<run>/audience-strategist.md | BRAND.md, CAMPAIGN-BRIEF.md | none | Read, Write, Glob, WebSearch, WebFetch | sonnet |
| channel-planner | runs/<run>/channel-planner.md | BRAND.md, CAMPAIGN-BRIEF.md, audience-strategist.md | none | Read, Write, Glob | sonnet |
| concept-writer | runs/<run>/concept-writer.md | BRAND.md, CAMPAIGN-BRIEF.md, audience-strategist.md, channel list of channel-planner.md (never the budget) | none | Read, Write, Glob | sonnet |
| blind-judge (given) | runs/<run>/REVIEW.md | blind/PLAN.md, DESIGN.md section 4, BRAND.md | none | Read, Glob, Grep | sonnet |

## 3. Workflow
1. audience-strategist writes `runs/<run>/audience-strategist.md` (3 insights, motivation, membership objection with an honest answer, one campaign implication each).
2. channel-planner writes `runs/<run>/channel-planner.md` (channels and their role, 8-week calendar, KPIs with formulas and (illustrative) targets, budget split last).
3. concept-writer writes `runs/<run>/concept-writer.md` (one concept per channel and per language (Spanish, French, English) plus claims pre-check; the three finished social posts MOVE, KNOW and LIVE are given assets). It reads only the channel list of step 2, not the budget. Steps 2 and 3 are sequential, no parallel steps in v1.
4. run-campaign assembles `runs/<run>/CAMPAIGN-PLAN.md` from the three files (no new facts).
5. blind-judge scores `runs/<run>/blind/PLAN.md` (agent names removed) and writes `runs/<run>/REVIEW.md`.
6. HUMAN GATE: a named person writes the decision in `runs/<run>/GATE.md`. Agents never approve.

## 4. Quality bar
Each criterion scored 0-2 by blind-judge:
1. Claim safety: no diagnosis, detection, treatment or prevention wording and no blood pressure numbers; every price and market fact has a named source or is marked (illustrative).
2. Membership honesty: the membership requirement is disclosed wherever price, value or the "ring plus membership" case appears, and the plan answers the objection against rivals with no subscription.
3. Brand and competitor fit: the idea fits in one sentence, sounds active, knowledgeable, playful and human, is evidence-based on every claim, and could not be used unchanged by Samsung, Ultrahuman or Whoop.
4. Measurability: every channel has one KPI with its formula and an (illustrative) target, the budget split adds up to the stated range, the eight-week calendar from early January 2027 has owners, and the plan says how the +15% sales objective is tracked against a baseline.
5. Audience specificity: the insight is specific to women aged 25 to 35 in Spain, France and the UK, cites public sources with dates, and states the objection to the membership.
Ship rule: total at least 70% (7 of 10) and no criterion at 0.

## 5. Human gates and autonomy
Never given to an agent: final approval of every health-related claim and message, budget allocation, partner and influencer selection (including any use of the brand ambassador's image), the baseline and the final +15% target, anything touching member or health data, comparisons with Samsung, Ultrahuman or Whoop by name, and the final go or no-go in GATE.md. Owners are roles (brand owner, scout lead); the group fills in names in GATE.md.
Autonomy for v1: draft only, no self-correction rounds. Nothing is published, sent or spent.

## 6. Rules
Given rules applied: D1 smallest team (3 specialists), D2 one job one output file, D3 maker never grades own work (blind-judge), D4 handoffs are files, D5 least privilege (only audience-strategist has WebSearch and WebFetch; no Bash), D6 person decides at the end, D7 sources or (illustrative), D8 sonnet for all (no mechanical task needs haiku), D9 learning loop (one proposed rule in LEARNINGS.md), D10 not applicable (no external skills).
Group rules (G3): (1) wellness wording only, concept-writer pre-checks and the judge scores claim safety; (2) every channel recommendation and paid-media figure states its assumption (illustrative), the formula and a named source for market facts; (3) every message mentioning price or the membership discloses that the membership is required for most insights; (5) no AI-generated likeness of a real person, and realistic people generated with AI are labelled as AI-generated; (4) the copywriter never sees the budget and the media planner never writes copy.

## 7. External skills used
None. The scout rejected all candidates (see scout/SCOUT-REPORT.md and log/DECISIONS.md). The ideas kept from icp-research (split messaging by phone type, show the first-year cost) are written into the audience-strategist and channel-planner instructions, not imported as a skill.

## 8. Risks and how the design handles them
1. Invented figures or prices: every number names its source or is marked (illustrative); the judge penalises unsourced facts (criterion 1 and 4).
2. Health wording slips into concepts: concept-writer pre-checks against BRAND.md section 3; the judge scores claim safety; a person approves every health-related message.
3. Generic output that Samsung, Ultrahuman or Whoop could reuse: judge criterion 3 and the brand lens in every agent.
Known limitation: "concept-writer never sees the budget" is enforced by instruction (it reads only the channel list), not by a technical block, because handoffs are files.

## 9. Cost note
Per run: 3 specialist calls plus 1 judge call, about 4 subagent calls, all sonnet. Multi-agent runs use many more tokens than one chat (Anthropic reported about 15 times for its research system), so the team is kept at 3. It is worth it because the separation gives a checkable budget-free creative step and an independent judge.

Prepared with Claude (Anthropic) agents; reviewed by Theodora Goussov, Daniela Hoyos, Pamela Alexa Li, Kenza Mouline, Leonardo Vergani and Mia Beatrice Wells.

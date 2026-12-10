# DESIGN.md · Agent team for MAREA (Barcelona)

Approved by: Example Owner, 9 Dec 2026. Version: v1. (Example file: figures illustrative.)

## 1. The job
Consideration and first purchase among amateur runners 25 to 45 in Barcelona before the spring race season. Jobs covered: audience and insight, paid social plan, six-week content calendar (ES and CA).

## 2. Team
| Agent | Owns (one output file) | Reads | Preloaded skills (source) | Tools | Model |
|---|---|---|---|---|---|
| audience-strategist | audience-strategist.md: segments, insight, campaign idea | BRAND, brief | none | Read, Write, Glob, WebSearch, WebFetch | sonnet |
| paid-social-planner | paid-social-planner.md: budget split, audiences, formats, KPIs | BRAND, brief, audience-strategist.md | none (ads skill not yet tested on a paid task) | Read, Write, Glob | sonnet |
| content-planner | content-planner.md: 6-week calendar, posts, email, ES and CA | BRAND, brief, audience-strategist.md | social (coreyhaines31/marketingskills) | Read, Write, Glob | sonnet |
| claims-checker | claims-checker.md: flagged lines, claim, rule | BRAND, the two planners' files | none | Read, Glob, Grep, Write | sonnet |

## 3. Workflow
1. audience-strategist writes the segments, the insight and the campaign idea.
2. paid-social-planner and content-planner work in parallel from step 1.
3. claims-checker flags forbidden or unsupported claims in both files (it does not rewrite: rule M2).
4. The coordinator assembles CAMPAIGN-PLAN.md, including the claims-checker's flags as an open list.
5. blind-judge scores the plan against the Quality bar.
6. HUMAN GATE: the brand manager decides approve, revise or reject; claims flagged go to the regulatory owner.

## 4. Quality bar
The five criteria of GROUP 5 in the designer skill, each 0-2 (max 10). Ship rule: at least 7/10 and no criterion at 0.

## 5. Human gates and autonomy
Autonomy: draft only, no self-correction rounds in v1. Human-only: final creative approval (brand manager), health claims and anything involving minors (regulatory owner).

## 6. Rules
Given rules D1 to D10; group rules M1 (paid assumptions with formula), M2 (checker flags, never rewrites), M3 (insights sourced or labelled hypothesis).

## 7. External skills used
| Skill | Repo and path | Scout score /10 | Test result vs baseline | Approved by |
|---|---|---|---|---|
| social | coreyhaines31/marketingskills, skills/social | 10 | +3 judge, +3 humans (illustrative) | Example Owner |

## 8. Risks and how the design handles them
- Invented market figures: M3 and D7; the judge scores sourcing; the gate owner checks the Sources list.
- Forbidden claims slipping into copy: claims-checker plus regulatory owner at the gate.
- Generic plan: criterion 1 tests "would it work for a competitor?".

## 9. Cost note
Five subagent calls per run (four specialists and the judge), all sonnet, two in parallel. One generalist agent would be cheaper; we accept the cost because the claims check and the blind judge are independent of the writers, which is the control we need.

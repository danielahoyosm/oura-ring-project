# EVIDENCE-SLIDE.md · one slide for your capstone deck

Title suggestion: "Our AI marketing team for Oura Ring: how we built it and what it produced"

Every number comes from a file in the repo.

- **The team** (design/DESIGN.md): three specialist agents (audience-strategist, channel-planner, concept-writer) and a blind judge. A person makes the final decision at the gate. Daniela Hoyos, the brand owner, signed every gate (launch-v1, launch-v2, launch-v3).
- **How we chose the parts** (scout/SCOUT-REPORT.md): we looked at 4 skills. 3 passed the safety scan. 1 failed it (RED) and we excluded it. We tested plain Claude against icp-research and marketing-plan, blind. icp-research scored +1/10 (judge) and +2/10 (humans) over plain Claude, so it did not clear our bar of 2 points in both. marketing-plan scored +0 and +1. We imported nothing. We kept two ideas from icp-research: split messages by phone type and work out the first-year cost (now an internal note only).
- **What it produced** (runs/launch-v3/): an eight-week plan for women aged 25 to 35 in Spain, France and the UK, with copy in Spanish, French and English. The goal is +15% Ring 5 sales vs baseline. The target is proposed and the baseline is unknown (illustrative). The blind judge scored it 8/10 and it passes the ship rule. The weakest criteria are audience specificity and brand fit (1/2 each). We found no public source for women aged 25 to 35 in any of the three markets.
- **How it improved**: launch-v1 (Spain only, six weeks) scored 9/10. launch-v2 and launch-v3 follow the capstone brief and scored 8/10 each. Daniela chose "revise" at all three gates. Between v2 and v3 we set a pricing rule for copy, added a difference from Whoop (the ring as jewellery and the morning ritual, not price) and used Oura's official membership page (EUR 5.99 per month or EUR 69.99 per year in the EU, 1 December 2026).
- **Still open for people**: confirm the baseline and the +15%, get the copy checked by native speakers, and approve the health lines and the budget. The Coco Gauff photo is a university mock-up and is never published.
- **What we would not automate** (design/DESIGN.md section 5): health claims, the budget, partner and influencer choice, member data, comparisons with competitors by name, and the final go or no-go.
- **Cost and control**: 4 subagent calls per run (3 specialists and 1 judge), all on sonnet. No agent published, sent or spent anything.
- **Repo**: https://github.com/danielahoyosm/oura-ring-project (private; share only if the group chooses).

AI use declaration (syllabus wording) on the slide or in the appendix.

Prepared with Claude (Anthropic) agents; reviewed by Theodora Goussov, Daniela Hoyos, Pamela Alexa Li, Kenza Mouline, Leonardo Vergani and Mia Beatrice Wells.

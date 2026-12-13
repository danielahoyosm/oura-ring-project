# EVIDENCE-SLIDE.md · one slide for your capstone deck

Title suggestion: "Our AI marketing team for Oura Ring: how we built it and what it produced"

Every number comes from a file in the repo.

- **The team** (design/DESIGN.md): 3 specialist agents plus a blind judge: audience-strategist, channel-planner, concept-writer, blind-judge; the workflow ends at a human gate; the decision in runs/launch-v1/GATE.md was signed by the brand owner, Daniela Hoyos.
- **How we chose its parts** (scout/SCOUT-REPORT.md): 4 candidates scouted (3 scanned GREEN, 1 inbox skill scanned RED and excluded); 3 conditions tested blind (plain Claude, icp-research, marketing-plan). Imported none. icp-research ranked above plain Claude but by only +1/10 (judge) and +2/10 (humans), short of our 2-point bar; marketing-plan scored +0 (judge) and +1 (humans). We kept two ideas from icp-research (split messaging by phone type, show the first-year cost) without importing the skill.
- **What it produced** (runs/launch-v1/): a six-week campaign plan for Spain scored 9/10 by the blind judge (ship rule passed; score given before the later price and wording fixes); its weakest criterion was audience specificity (1/2). Before using it in this deck we changed one thing: the weakest criterion, an unreliable sleep statistic, was replaced with two checkable public surveys (SEN, 1,002 participants; Takeda, 1,200 adults); the brand owner decided "revise" at the gate (runs/launch-v1/GATE.md), after which we confirmed the Spanish ring and membership prices on Oura's pages (EUR 429 or 529 for the ring; EUR 5.99 per month or EUR 69.99 per year for the membership) and added the iOS requirement; only the minimum Android version, human approval of health lines, a native-speaker check of the Spanish copy and the budget decision remain open.
- **What we would not automate** (design/DESIGN.md section 5): health-related claims, budget allocation, partner and influencer selection, member data, competitor comparisons by name, and the final go or no-go.
- **Cost and control**: 4 subagent calls per run (3 specialists plus 1 judge), all on sonnet; nothing published, sent or spent by an agent.
- **Repo**: https://github.com/danielahoyosm/oura-ring-project (private; share only if the group chooses).

AI use declaration (syllabus wording) on the slide or in the appendix.

Prepared with Claude (Anthropic) agents; reviewed by Theodora Goussov, Daniela Hoyos, Pamela Alexa Li, Kenza Mouline, Leonardo Vergani and Mia Beatrice Wells.

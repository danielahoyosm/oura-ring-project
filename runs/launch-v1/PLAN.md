# PLAN.md · run launch-v1

Workflow from design/DESIGN.md section 3:
1. audience-strategist -> runs/launch-v1/audience-strategist.md
2. channel-planner -> runs/launch-v1/channel-planner.md (reads step 1)
3. concept-writer -> runs/launch-v1/concept-writer.md (reads step 1 and the channel list of step 2, never the budget)
4. Assembly -> runs/launch-v1/CAMPAIGN-PLAN.md
5. blind-judge -> runs/launch-v1/REVIEW.md (reads runs/launch-v1/blind/PLAN.md)
6. Human gate -> runs/launch-v1/GATE.md (a person decides)

Executed sequentially (no parallel steps in v1). Subagent run notes below.

## Run notes
- Steps 1-3 ran sequentially as separate subagent calls (sonnet), steps 4-5 by the orchestrator and blind-judge. Total subagent calls: 4.
- Note: the specialist files were run through general-purpose subagents that were told to follow the .claude/agents/<name>.md file, because the new agent files were not yet registered in this session.
- concept-writer reported that it saw no budget figures.

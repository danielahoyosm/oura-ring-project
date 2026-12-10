---
name: run-campaign
description: Runs the group's agent team on briefs/CAMPAIGN-BRIEF.md following design/DESIGN.md, has blind-judge score the result, and stops at the human gate. Use only when the group types /run-campaign <run-name>.
argument-hint: "<run-name>"
disable-model-invocation: true
---

# Run the campaign team

Run name: `$ARGUMENTS` (if empty, ask for one: short, no spaces).

1. **Check.** `design/DESIGN.md` exists and the agents it lists exist in `.claude/agents/`. `briefs/CAMPAIGN-BRIEF.md` has no TODO. If anything is missing, say what and stop.
2. **Plan.** Create `runs/$ARGUMENTS/`. Write `runs/$ARGUMENTS/PLAN.md`: the workflow steps from DESIGN.md section 3, with the file each step will produce. Tell the group the plan in three lines.
3. **Delegate.** Follow the workflow. For each step, start the named subagent with: the run name, the brief, and the list of files it must read. Steps marked parallel run in parallel (at most three at once). Do not write the specialists' files yourself. If a subagent fails, retry it once; if it fails again, note it in PLAN.md and continue.
4. **Assemble.** Write `runs/$ARGUMENTS/CAMPAIGN-PLAN.md`: one document built from the specialists' files, in this order: campaign idea and key message; audience and insight; channel plan and budget split; concepts per channel; 6-week calendar; KPIs (formula, target, source or illustrative); risks. Keep every Sources list. Do not add new facts while assembling.
5. **Judge blind.** Copy CAMPAIGN-PLAN.md to `runs/$ARGUMENTS/blind/PLAN.md` with agent names removed. Ask `blind-judge` to score it against the Quality bar in DESIGN.md section 4. Save its answer as `runs/$ARGUMENTS/REVIEW.md`.
6. **Gate.** Write `runs/$ARGUMENTS/GATE.md`: score, ship rule result, the three most important fixes, and two lines for the human owner: `Decision: approve / revise / reject` and `Decided by:`. **STOP AND WAIT.** Never fill the decision yourself.
7. **Learn.** Propose at most one rule in `log/LEARNINGS.md` from the lowest-scoring criterion: the failure, the evidence (file and line) and the rule text. Do not activate it.
8. **Report** in five lines: files produced, score, ship rule, top fix, minutes elapsed and number of subagent calls.

Nothing in this run publishes, sends or spends.

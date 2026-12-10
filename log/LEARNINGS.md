# LEARNINGS.md · what went wrong and the rule it suggests

Agents propose; people approve. An approved rule moves to "Approved rules" in CLAUDE.md.

| Date | Run | What failed (evidence) | Proposed rule | Status (proposed / approved by <name> / rejected) |
|---|---|---|---|---|

## launch-v1 · proposed rule (not active until a person approves it)
- Failure: lowest criterion was audience specificity (1/2). The audience file relied on a news headline that contradicted its own figure, and found no Spain-specific source for 28-40 urban professionals.
- Evidence: runs/launch-v1/audience-strategist.md section 4 ("Not found" note and SEN headline mismatch); runs/launch-v1/REVIEW.md criterion 5.
- Proposed rule: "Every audience statistic must be checked against its original source (not a news headline) and the file must say which statistics are Spain-specific for the target segment and which are general; where none exists, say so in the plan."

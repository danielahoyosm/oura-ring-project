# LEARNINGS.md · what went wrong and the rule it suggests

Agents propose; people approve. An approved rule moves to "Approved rules" in CLAUDE.md.

| Date | Run | What failed (evidence) | Proposed rule | Status (proposed / approved by <name> / rejected) |
|---|---|---|---|---|

## launch-v1 · proposed rule (not active until a person approves it)
- Failure: lowest criterion was audience specificity (1/2). The audience file relied on a news headline that contradicted its own figure, and found no Spain-specific source for 28-40 urban professionals.
- Evidence: runs/launch-v1/audience-strategist.md section 4 ("Not found" note and SEN headline mismatch); runs/launch-v1/REVIEW.md criterion 5.
- Proposed rule: "Every audience statistic must be checked against its original source (not a news headline) and the file must say which statistics are Spain-specific for the target segment and which are general; where none exists, say so in the plan."

## launch-v2 · proposed rule (not active until a person approves it)
- Failure: the plan contradicted itself on whether first-year totals appear in copy, because the specialists worked from different instructions (audience part: use them; concept part: leave them out until sourced). The judge scored claim consistency down as a weak spot and audience specificity at 1/2.
- Evidence: runs/launch-v2/REVIEW.md (criterion 1 weak spot, fix 1); runs/launch-v2/audience-strategist.md section 2 (Insight 2 and 3 implications) vs runs/launch-v2/concept-writer.md section 1 ("No first-year totals in copy").
- Proposed rule: "When a derived figure (a total or an estimate) is used in copy, the brief or BRAND.md must say once whether it may appear in copy; specialists that disagree flag it for a person instead of each deciding, and the assembled plan must apply one rule everywhere."

## launch-v3 · proposed rule (not active until a person approves it)
- Failure: the lowest criteria were audience specificity and brand and competitor fit (1/2 each). No source specific to women aged 25 to 35 exists in any market, and the idea's jewellery half is not ownable against ring rivals. The assembled plan also kept stale section references after the specialists' files were merged.
- Evidence: runs/launch-v3/REVIEW.md (criteria 3 and 5, fix 3); runs/launch-v3/audience-strategist.md section 4 (no 25-to-35 source in any market).
- Proposed rule: "When no public source exists for the target segment, the audience file must label each insight as a hypothesis and name one cheap validation step (survey, social listening or interview) for a person to run; and every idea must name one verifiable, sourced, brand-only proof point."


# Design rules (given; your skill adds its own in GROUP 3)

These come from what has worked in practice for agent teams and from what we tested in Sessions 5 and 6. Each rule is written so a reviewer can say pass or fail.

**D1. Smallest team that does the job.** Three to five specialist agents plus the blind judge. Every agent must own an output nobody else writes. If two agents could be merged without losing a check, merge them. Anthropic's guidance on building agents makes the same point: start with the simplest pattern and add agents only when they demonstrably improve the result. Multi-agent systems also cost more: Anthropic reported that its multi-agent research system used about 15 times the tokens of a chat.

**D2. One job, one output file.** Each agent writes exactly one file in `runs/<run>/`, named after the agent, with a fixed structure stated in its instructions.

**D3. Maker never grades its own work.** The `blind-judge` scores the plan without knowing which agent wrote what, against the Quality bar. No specialist scores itself.

**D4. Handoffs are files, not memory.** An agent reads the brief, BRAND.md and the files of the agents before it; nothing else is assumed.

**D5. Least privilege.** Specialists get `Read, Write, Glob` (and `WebSearch, WebFetch` only for research roles). No agent gets `Bash` unless it runs a check script. No agent can publish, send or spend: none has a tool for it.

**D6. A person decides at the end.** The workflow ends at a HUMAN GATE with a named owner. Agents never mark anything as approved.

**D7. Sources or "(illustrative)".** Every number names its source or is marked (illustrative). Research agents list Sources with date.

**D8. Model per risk.** `sonnet` for specialists and the judge; `haiku` only for mechanical formatting; never the biggest model by default. Cost is a design variable.

**D9. Learning loop.** After each run, the judge's lowest-scoring criterion becomes at most one proposed rule in `log/LEARNINGS.md`. People approve rules; agents do not.

**D10. Imported skills are cited.** An agent that preloads an external skill (`skills:` field) names it in DESIGN.md with its source and the scout's test result.

Source for D1: Anthropic, "Building effective agents" (December 2024); Anthropic Engineering, "How we built our multi-agent research system" (June 2025).

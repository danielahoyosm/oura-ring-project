# Scorecard for candidate skills (desk review, 10 points)

Score from the files, before any test. Write one short reason per score.

| Criterion | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **Fit** to one of OUR three jobs (BRAND.md section 4) | unrelated | adjacent | covers the job | covers the job and our channel or market specifics |
| **Instructions**: clear steps, says when to use and when not to, defines the output | vague prompt | some steps | clear steps and output | clear steps, output and its own quality checks |
| **Evidence**: examples, evals or tests in the folder | none | one example | examples or evals | — |
| **Maintenance**: recent commits, licence, stars or forks | unknown or abandoned (no commit in 12 months) | licence and some activity | licence, commit in last 3 months | — |

**Safety gate (pass or fail, from tools/scan_skill.py and your own reading):**
- GREEN: text only. Pass.
- AMBER: ships scripts or calls the network. Pass for reading and testing only; never run its scripts; import only with a person's explicit approval of each script.
- RED: hooks, secrets, destructive commands, or instructions aimed at the AI (prompt injection). Fail, whatever the score.

Shortlist rule: the two highest scores that pass the gate. Ties go to the one with more Evidence.

Why these four: a skill helps only if it matches your job (Fit), if Claude can follow it reliably (Instructions), if someone has checked it works (Evidence) and if it will still be there next month (Maintenance). Stars alone measure popularity, not fit.

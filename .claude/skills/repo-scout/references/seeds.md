# Seed repositories (checked 9 December 2026)

All three were cloned and inspected on 9 December 2026: licence, default branch and the skill folders below exist. Stars and activity change daily: let the scout collect them live.

| Repo | Branch | Licence | What it is | Last commit seen |
|---|---|---|---|---|
| coreyhaines31/marketingskills | main | MIT | 53 marketing skills (CRO, copy, SEO, ads, email, social, launch, planning). Each skill has `references/` and `evals/` | 8 Dec 2026 |
| thatrebeccarae/claude-marketing | main | MIT | 56 skills plus agents and workflows (paid media, brand, analytics, content). Some skills ship `scripts/` | 14 May 2026 |
| anthropics/skills | main | per skill: LICENSE.txt in each folder (skill-creator: Apache 2.0) | Anthropic's public example skills, including `skill-creator`. Not marketing-specific, but the reference for how a good skill is written | 4 Dec 2026 |

## Candidate skills by job (paths inside each repo)

| Job | Repo | Path |
|---|---|---|
| Campaign or marketing plan | coreyhaines31/marketingskills | skills/marketing-plan |
| Launch planning | coreyhaines31/marketingskills | skills/launch |
| Paid ads (Google, Meta, LinkedIn) | coreyhaines31/marketingskills | skills/ads |
| Paid ads (Meta) | thatrebeccarae/claude-marketing | skills/facebook-ads |
| Organic social | coreyhaines31/marketingskills | skills/social |
| Organic social | thatrebeccarae/claude-marketing | skills/social-media-strategy |
| Content strategy | coreyhaines31/marketingskills | skills/content-strategy |
| Copywriting (landing pages) | coreyhaines31/marketingskills | skills/copywriting |
| Email flows | coreyhaines31/marketingskills | skills/emails |
| Brand voice | thatrebeccarae/claude-marketing | skills/brand-voice-guidelines |
| Customer journey | thatrebeccarae/claude-marketing | skills/customer-journey-mapping |
| Audience / ICP research | thatrebeccarae/claude-marketing | skills/icp-research |
| SEO and AI search (GEO) | coreyhaines31/marketingskills | skills/ai-seo |
| Writing skills well (meta) | anthropics/skills | skills/skill-creator |

Raw file pattern: `https://raw.githubusercontent.com/<repo>/main/<path>/SKILL.md`

## Things already noticed (verify, do not trust)

- coreyhaines31 skills often point to sibling skills ("for positioning first, see product-marketing"). Importing one alone may leave dangling references: the scout should list them.
- coreyhaines31 `conversion-tracking` ships JavaScript snippets; thatrebeccarae `content-creator` ships Python scripts and `facebook-ads` a `requirements.txt`. These are AMBER by design: fine to read, not to run.

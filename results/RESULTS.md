# Results

Claude Code in Harbor, AWS Bedrock, Claude 5.5 models. Real = the author's 2023–2025 filed assessments (errors only, amounts withheld). Synthetic = `cases/` (fake). Reward = weighted share of 11 assessment fields within ₪100 / 0.5%.

## Skill versions (Sonnet 5.5)

| Version | Synthetic (16): reward · balance ±₪100 | Real 2023–25: reward · balance ±₪100 | Reviewer ran |
|---|---|---|---|
| no skill | 0.52 · 0/16 | 0.48 · 0/6 | – |
| v1 calculator + mapping | 1.00 · 13/13 | 0.86 · 1/3 | – |
| v2 + fee rule + reviewer | 1.00 · 16/16 | 0.81 · 4/9 | 7/25 |
| v3 + foreign-loss ordering | 1.00 · 16/16 | **0.93 · 5/6** | 9/22 |
| v4 + reviewer enforced by script | 1.00 · 16/16 | 0.92 · 4/6 | **22/22** |

Remaining real misses for v3/v4 are ₪110–135 on the 2025 balance and ~₪270 of 2024 foreign income converted at a different exchange rate.

## Models

| Model | Arm | Synthetic: reward · balance | Real: reward · balance | Avg cost $ (real) | Avg min (real) |
|---|---|---|---|---|---|
| Haiku 5.5 | no skill | 0.53 · 1/16 | 0.35 · 0/6 | 0.50 | 8.6 |
| Haiku 5.5 | skill v3 | 0.97 · 15/16 | 0.87 · 3/6 | 0.78 | 12.7 |
| Sonnet 5.5 | no skill | 0.52 · 0/16 | 0.48 · 0/6 | 0.62 | 3.7 |
| Sonnet 5.5 | skill v3 | **1.00 · 16/16** | **0.93 · 5/6** | 0.52 | 2.5 |
| Opus 5.5 | no skill | 0.58 · 0/16 | 0.60 · 1/6 | 1.41 | 4.6 |
| Opus 5.5 | skill v3 | 0.83* · 9/16 | 0.83 · 2/6 | 2.13 | 6.3 |

\*Opus was the only model to give the synthetic persona the extra 0.5 credit point for a woman: the persona was named "Dana" while the answer key assumed 2.25 points. That is a test-data bug, now fixed (the persona is stated as male). Without it Opus would have scored 1.00 on those 7 cases. On the real years Opus's misses are ₪100–135 off the 2025 balance.

The skill matters more than the model: every model jumps from ~0.5 to 0.83–1.00, and Haiku with the skill beats Opus without it. Sonnet with the skill is the best and among the cheapest per real return.

Reproduce: `tools/bench.sh --prefix b55 --skill skill-versions/v3/israel-annual-tax`, then `python3 tools/score.py --summary <jobs>`.

## Final rerun — skill v5 (v4 + 2026 rules + per-year references), 17 synthetic cases incl. 2026, persona fixed

| Model | Skill v5: reward · balance ±₪100 · reviewer ran | No skill on the 2026 case | Avg cost $ / case | Avg min / case |
|---|---|---|---|---|
| Haiku 5.5 | **1.00 · 17/17 · 17/17** | 0.36 | 0.01 | 1.6 |
| Sonnet 5.5 | **1.00 · 17/17 · 17/17** | 0.36 | 0.11 | 0.8 |
| Opus 5.5 | **1.00 · 17/17 · 17/17** | 0.50 | 0.27 | 1.1 |

With the persona bug fixed Opus also scores 1.00. Without the skill no model applies the 2026 brackets correctly.

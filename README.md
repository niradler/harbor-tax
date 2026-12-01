# harbor-tax

A Claude Code skill that drafts the Israeli annual tax return (טופס 1301) and the expected assessment (השומה הצפויה) for a salaried employee with RSUs, Israeli and foreign brokers, מס יסף and the usual credits, plus the [Harbor](https://github.com/harbor-framework/harbor) evals that measured and improved it across skill versions and across Claude Haiku, Sonnet and Opus 5.5.

The output is a draft for you and your accountant to review. It does not replace the accountant.

Lab notes and sources: [docs/LAB_NOTES.md](docs/LAB_NOTES.md), [docs/SOURCES.md](docs/SOURCES.md) · Write-up: [Piece by Piece](https://blog.niradler.com/teaching-claude-israeli-tax-return-harbor) · Scores: [results/RESULTS.md](results/RESULTS.md)

## How it works

```mermaid
flowchart LR
  subgraph gen["tools/make_cases.py"]
    S[scenario spec] --> D[fake 106 / 867 / IBKR / receipts]
    S --> C[taxcalc.py] --> A[answer.json]
  end
  D --> B["tools/build_task.py"]
  A --> B
  B --> T["Harbor task<br/>environment/docs · instruction.md · tests/grade.py + answer.json"]
  T --> R["harbor run<br/>-a claude-code -m haiku|sonnet|opus-5-5<br/>--skill skill-versions/vN"]
  R --> AG["agent in container<br/>reads docs → facts.json → taxcalc.py → reviewer subagent → result.json"]
  AG --> V["verifier: grade.py<br/>reward · balance_ok · fields_ok"]
  V --> SC["tools/score.py<br/>tables per job / model / version"]
```

Inside the task the agent sees only `/app/docs`. The answer key is in `tests/`, which Harbor uploads after the agent finishes.

## Repository

| Path | What |
|---|---|
| `skill/israel-annual-tax/` | the current skill: `SKILL.md`, `references/year-rules.md`, `references/documents.md`, `scripts/taxcalc.py` |
| `skill-versions/` | every version that was benchmarked (`v0-draft`, `v1`, `v3`, `v4`, `v5` = v4 + 2026) |
| `cases/src/<year>-<nn>-<scenario>/` | synthetic taxpayer documents, `facts.json`, `answer.json` (all fake) |
| `cases/tasks/<year>-<nn>-<scenario>/` | the same cases as Harbor tasks, with an oracle solution |
| `tools/make_cases.py` | scenario specs → documents + answer keys → tasks |
| `tools/build_task.py` | docs folder + answer key → Harbor task (`--solution` adds the oracle) |
| `tools/grade.py` | verifier; `python3 tools/grade.py --self-check` |
| `tools/run.sh` | one arm (no skill or a skill dir) over a task set |
| `tools/bench.sh` | models × {no skill, skill} over synthetic and real sets |
| `tools/score.py` | per-task tables, `--misses` for wrong fields, `--summary` for reward/balance/reviewer/cost/time per job |
| `results/RESULTS.md` | the published numbers |

## Quick start

Requirements: Docker, [Harbor](https://github.com/harbor-framework/harbor) ≥ 0.27, Python 3.12, and either a Claude subscription token or AWS Bedrock access.

```bash
python3 skill/israel-annual-tax/scripts/taxcalc.py --self-check   # calculator invariants
python3 tools/grade.py --self-check                               # grader invariants
python3 tools/make_cases.py                                       # regenerate the 17 synthetic tasks
harbor run -p cases/tasks -a oracle -y                            # harness check: every task scores 1.0, no model calls

export CLAUDE_CODE_OAUTH_TOKEN=...                                # from `claude setup-token`; omit to use Bedrock via your AWS profile
tools/run.sh --tasks cases/tasks --arm none --name vanilla
tools/run.sh --tasks cases/tasks --arm skill/israel-annual-tax --name skill
python3 tools/score.py --summary vanilla skill
tools/bench.sh --prefix b55                                       # Haiku / Sonnet / Opus 5.5
```

## Use the skill on your own documents

Copy `skill/israel-annual-tax` to `~/.claude/skills/`, put your year's documents in a folder, and ask Claude Code to prepare the return for that year. It extracts `facts.json` with a source for every number, runs the calculator, has a reviewer subagent check the extraction, and asks you for anything it cannot read (for example the accountant's invoice).

## Ground truth and privacy

`taxcalc.py` was calibrated against three real filed assessments (2023–2025) to within ₪2. Those documents, answer keys and run logs stay on the author's machine (`private/`, git-ignored) and are reported here only as errors, never as amounts. Everything under `cases/` is fake.

## Scope

Tax years 2023–2026 (2026 validated on synthetic cases only), Israeli resident, separate calculation: salary from one or more employers, section 102 RSU/ESOP (ordinary + capital track), 867, IBKR, US withholding and the foreign tax credit, loss offsets and carry-forward, surtax including the 2025 capital surtax, credit points, pension, life-insurance and donation credits, accountant fee. Not covered: self-employment, rental income, joint/spouse calculation, credit-point details beyond what the documents state.

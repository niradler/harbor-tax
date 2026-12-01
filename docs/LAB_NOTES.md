# Lab notes — how this was built

Raw material for the article: what was done, in what order, what was found, and what Harbor was good and bad at. Numbers are in `results/RESULTS.md`; sources in `docs/SOURCES.md`.

## Goal

Make a Claude Code skill that drafts the Israeli annual return (1301) and expected assessment for a salaried employee with RSUs and foreign brokers, and prove with evals how much the skill helps. "Training" means improving the skill (instructions + scripts), not model weights. The output is a draft for review with an accountant, never a replacement.

## Timeline

| Step | What | Result |
|---|---|---|
| 1 | Sorted real 2023–2025 folders into inputs vs answer key (השומה הצפויה, העתק דוח, 1301, נספח פרוטים are answers) | answer keys: 11 fields per year |
| 2 | Wrote `taxcalc.py`, calibrated until it reproduced all 3 real assessments within ₪2 | found pooled foreign-tax-credit cap |
| 3 | Harbor task for real 2025, `nop` smoke test | reward 0, harness works |
| 4 | Baseline: vanilla Sonnet and the pre-existing draft skill (v0) on real 2025 | both 0.43; 5% surtax error, pension credit uncapped |
| 5 | 13 synthetic cases, skill v1 (calculator + mapping rules) | synthetic 0.49 → 1.00; real 0.86 |
| 6 | Root-caused a ~₪1.4k salary gap in 2024/2025 | accountant fee incl. VAT deducted from salary (נספח פרוטים: "ניכוי שכ"ט רו"ח") |
| 7 | v2: fee rule + reviewer subagent; 3 trap cases (fee, duplicate 106, RSU inside employer 106) | real 0.81, reviewer ran only 7/25 |
| 8 | Root-caused ₪200 gap in 2024 | section 29: foreign loss offsets foreign income first, kills the foreign tax credit |
| 9 | v3: loss ordering in calculator | real 0.93, 5/6 balances within ₪100 |
| 10 | v4: `taxcalc --review` gate, result marked DRAFT without reviewer output | reviewer adherence 22/22, accuracy unchanged |
| 11 | Benchmark Haiku / Sonnet / Opus 5.5 × no skill / skill v3 | skill ≫ model; Sonnet+skill best |
| 12 | Found test-data bug: persona "Dana" (female) but answer key 2.25 points; Opus correctly added 0.5 | persona made explicitly male; rerun |
| 13 | v5: 2026 rules (20%/31% brackets widened), per-year reference files, accountant notice; 2026 case | all 3 models 1.00, 17/17 balances, reviewer 17/17; no-skill fails 2026 (0.36–0.50) |
| 14 | Renamed cases to `<year>-<nn>-<scenario>`; per-year skill references `references/years/<year>.md` | |
| 15 | Fresh clone check: self-checks, byte-identical case regeneration, oracle 1.0 / nop 0.0 on all tasks | harness reproducible |

## How the eval is wired

- **Task** = one taxpayer-year. `environment/docs/` is baked into the image; `instruction.md` asks for `/app/output/result.json` (11 fields) and `notes.md` (every number with its source).
- **Verifier** = `tests/grade.py` + `tests/answer.json`, `environment_mode = "shared"`: Harbor uploads `tests/` only after the agent finishes, so the answer is never visible to the agent.
- **Reward** = weighted share of fields within max(₪100, 0.5%); balance ×3, tax due ×2. `reward.json` also carries `balance_ok` (strict ₪100) and `fields_ok`, which Harbor shows as extra columns.
- **Arms** = `--skill <dir>` (or none). Every benchmarked skill version is frozen under `skill-versions/` so a later edit never changes a running job.
- **Real years** live in git-ignored `private/` and run only locally.

## Harbor — what worked

- `harbor task init` scaffold + `task.toml` `[verifier] environment_mode = "shared"` is all the isolation needed for hidden answers.
- `--skill <dir>` makes A/B of skill versions a one-flag change.
- `-a nop` and `-a oracle` (with `solution/solve.sh` copying the answer) validate the grader and the task build without spending model tokens. Run them first on any new case.
- `reward.json` with several numeric keys → Harbor prints each as a column; no custom reporting needed for a first look.
- `--artifact /app/output` brings back the agent's notes for failure analysis.
- `-k N` attempts expose variance cheaply; real years needed it (same skill: 2/3 vs 3/3 exact).
- Per-trial `result.json` has tokens, cost and per-phase timings — enough for cost/latency columns.
- `agent/claude-code.txt` is the full stream-json transcript: counting `tool_use` events per trial is how reviewer adherence was measured.
- `-m bedrock/us.anthropic.claude-<model>` switches model with no other change.

## Harbor — what hurt (and the workaround)

- **Auth**: claude-code with the Claude subscription needs `CLAUDE_CODE_OAUTH_TOKEN` from `claude setup-token` (interactive). With AWS SSO, `AWS_PROFILE` is forwarded into the container where it means nothing — export real credentials (`aws configure export-credentials --format env`) and unset the profile (`tools/run.sh` does this).
- **Image builds dominate wall time**: one image per task; regenerating cases changes the docs → every image rebuilds; 3 parallel jobs build the same images concurrently. Pre-install `nodejs npm procps` in the Dockerfile (saves ~2 min/trial of agent setup).
- **Tests are read from the task dir at verification time**: regenerating `cases/tasks` while a job runs can grade against new answers. Freeze inputs during a run.
- **Glob of a dataset dir**: `-p <dir>` runs every task under it; symlink folders work for ad-hoc subsets (`private/realset`, `private/case2026`).
- **Cost numbers** come from the agent's own accounting; subagent tokens may be under-counted. Treat as relative.
- **`bench.sh` runs both arms** — when you only need one arm, call `run.sh` directly to avoid paying for a duplicate baseline.
- zsh: unmatched globs abort loops (`no matches found`); use `bash -c 'shopt -s nullglob; …'` in watch loops.

## Skill design — what mattered

1. **Arithmetic out of the model.** `taxcalc.py` with a per-year table; the skill only maps documents → `facts.json`. Biggest single jump.
2. **Mapping rules over tax knowledge.** Field codes, what is double counted (pension certificates repeat the 106; "Copy of" files; RSU income already inside the employer 106), which documents are noise.
3. **Year files.** One reference file per year with "what changed"; the calculator holds the same numbers.
4. **Enforce process in scripts, not prose.** "Mandatory reviewer" in SKILL.md → 7/25. Calculator refusing to mark the result final without `--review` → 22/22.
5. **Ask when information is missing.** The fee invoice was not in the documents; no reading skill can fix that. Interactive use: the skill asks.

## Good / bad findings for the article

- Good: vanilla models read Hebrew PDFs (reversed, mis-encoded text) and 106/867/IBKR correctly — the failures were rules, not reading.
- Good: Haiku 5.5 + skill beats Opus 5.5 without it.
- Bad: online summaries ("surtax is 5% now") and the v0 draft were wrong for salaried filers.
- Bad: synthetic cases share the calculator with the skill — they test mapping, not law. Only real assessments test law.
- Bad: our own test data had a bug (gendered name vs credit points) that the strongest model exposed. Review fixtures like code.
- Open: ₪110–135 rounding residue on the real 2025 balance; ~₪270 FX-rate difference on 2024 foreign income.

## Reproduce

```bash
python3 skill/israel-annual-tax/scripts/taxcalc.py --self-check
python3 tools/grade.py --self-check
python3 tools/make_cases.py
harbor run -p cases/tasks -a oracle -y
tools/run.sh --tasks cases/tasks --arm skill-versions/v5/israel-annual-tax --name mine --model bedrock/us.anthropic.claude-sonnet-5-5
python3 tools/score.py --summary mine
```

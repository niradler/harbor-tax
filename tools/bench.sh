#!/bin/bash
set -uo pipefail
usage() { echo "usage: tools/bench.sh --prefix <name> [--models 'haiku-5-5 sonnet-5-5 opus-5-5'] [--skill skill/israel-annual-tax] [--synthetic cases/tasks] [--real <dir>] [--real-attempts 2] [--concurrent 6]"; }
PREFIX=""; MODELS="haiku-5-5 sonnet-5-5 opus-5-5"; SKILL=skill/israel-annual-tax; SYN=cases/tasks; REAL=""; RA=2; CONC=6
while [ $# -gt 0 ]; do case "$1" in
  --prefix) PREFIX=$2; shift 2;; --models) MODELS=$2; shift 2;; --skill) SKILL=$2; shift 2;;
  --synthetic) SYN=$2; shift 2;; --real) REAL=$2; shift 2;; --real-attempts) RA=$2; shift 2;; --concurrent) CONC=$2; shift 2;;
  -h|--help) usage; exit 0;; *) usage; exit 2;; esac; done
[ -n "$PREFIX" ] || { usage; exit 2; }
cd "$(dirname "$0")/.."
mkdir -p results
for m in $MODELS; do
  (
    for arm in none "$SKILL"; do
      tag=$([ "$arm" = none ] && echo vanilla || echo skill)
      tools/run.sh --tasks "$SYN" --arm "$arm" --name "$PREFIX-$m-$tag-syn" --model "bedrock/us.anthropic.claude-$m" --concurrent "$CONC" > "results/$PREFIX-$m-$tag-syn.log" 2>&1
      [ -n "$REAL" ] && tools/run.sh --tasks "$REAL" --arm "$arm" --name "$PREFIX-$m-$tag-real" --model "bedrock/us.anthropic.claude-$m" --attempts "$RA" --concurrent "$CONC" > "results/$PREFIX-$m-$tag-real.log" 2>&1
    done
  ) &
done
wait
echo "bench $PREFIX done"

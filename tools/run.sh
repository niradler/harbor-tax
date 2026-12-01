#!/bin/bash
set -euo pipefail
usage() { echo "usage: tools/run.sh --tasks <task-dir-or-glob-parent> --arm <none|SKILL_DIR> --name <job-name> [--model bedrock/us.anthropic.claude-sonnet-5-5] [--attempts 1] [--concurrent 4]"; }
MODEL=bedrock/us.anthropic.claude-sonnet-5-5; ATTEMPTS=1; CONC=4; TASKS=""; ARM=""; NAME=""
while [ $# -gt 0 ]; do case "$1" in
  --tasks) TASKS=$2; shift 2;; --arm) ARM=$2; shift 2;; --name) NAME=$2; shift 2;;
  --model) MODEL=$2; shift 2;; --attempts) ATTEMPTS=$2; shift 2;; --concurrent) CONC=$2; shift 2;;
  -h|--help) usage; exit 0;; *) usage; exit 2;; esac; done
[ -n "$TASKS" ] && [ -n "$ARM" ] && [ -n "$NAME" ] || { usage; exit 2; }
SKILL_ARGS=()
[ "$ARM" != "none" ] && SKILL_ARGS=(--skill "$ARM")
AUTH=()
if [ -n "${CLAUDE_CODE_OAUTH_TOKEN:-}" ]; then
  AUTH=(--ae CLAUDE_FORCE_OAUTH=1 --ae "CLAUDE_CODE_OAUTH_TOKEN=$CLAUDE_CODE_OAUTH_TOKEN")
  MODEL=${MODEL#bedrock/us.anthropic.}
else
  eval "$(aws configure export-credentials --format env)"
  unset AWS_PROFILE
  export CLAUDE_CODE_USE_BEDROCK=1 AWS_REGION=${AWS_REGION:-us-east-1}
fi
exec harbor run -p "$TASKS" -a claude-code -m "$MODEL" ${SKILL_ARGS[@]+"${SKILL_ARGS[@]}"} ${AUTH[@]+"${AUTH[@]}"} \
  --artifact /app/output -r 1 -k "$ATTEMPTS" -n "$CONC" -o jobs --job-name "$NAME" -y -q

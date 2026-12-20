#!/bin/sh
# Rebuild catalog / history / probes and push them if they changed.
#   hourly: refresh.sh          (catalog + history)
#   daily:  refresh.sh probe    (also runs the parameter probes)
#   every run also collects latency samples from the per-region probe Lambdas (src/latency.py)
# Needs AWS_BEARER_TOKEN_BEDROCK. The hourly tracker commits availability.json at :10, so run this off that minute.
set -eu
cd "$(dirname "$0")/.."
# cron has no shell profile: take the Bedrock API key from Claude Code's settings.json env (same key the pipeline uses)
if [ -z "${AWS_BEARER_TOKEN_BEDROCK:-}" ]; then
  AWS_BEARER_TOKEN_BEDROCK=$(python3 -c 'import json,os;print(json.load(open(os.path.expanduser("~/.claude/settings.json")))["env"]["AWS_BEARER_TOKEN_BEDROCK"])')
  export AWS_BEARER_TOKEN_BEDROCK
fi
git pull -q --rebase --autostash   # a human editing the clone must not break the hourly job (11-01 10:35 exit 128)
# AWS docs lifecycle table, once a day; the docs site being down must not stop the catalog
[ "${1:-}" = probe ] && { python3 src/lifecycle.py || echo "lifecycle skipped" >&2; }
python3 src/catalog.py
python3 src/regions_md.py || echo "regions_md skipped" >&2
python3 src/history.py
[ "${1:-}" = probe ] && python3 src/probe.py
# default quotas need IAM credentials (Service Quotas ignores the Bedrock API key); a failure must not stop the catalog push
[ "${1:-}" = probe ] && { AWS_PROFILE=${QUOTA_PROFILE:-lucasjhk} python3 src/quotas.py || echo "quotas skipped" >&2; }
# latency also needs IAM credentials (it invokes Lambda); same rule: never block the catalog push
AWS_PROFILE=${QUOTA_PROFILE:-lucasjhk} python3 src/latency.py || echo "latency skipped" >&2
# README tables (.github/README*.md generated block) from the data above; no timestamp inside, so it only commits on change
python3 src/readme_md.py || echo "readme_md skipped" >&2
FILES=".github/README.md .github/README.ko.md REGIONS.md docs/data/lifecycle.json docs/data/catalog.json docs/data/history.json docs/data/probes.json docs/data/quotas.json docs/data/latency.json"
git add $FILES 2>/dev/null || true
git diff --cached --quiet && exit 0
MSG="data: catalog/history/probes/latency $(date -u +%Y-%m-%dT%H:%MZ)"
# main accepts only signed commits (that keeps the retired outside collector from pushing); GitHub signs commits made through its API
python3 src/push_signed.py "$MSG" || { git pull -q --rebase --autostash; git add $FILES 2>/dev/null || true; python3 src/push_signed.py "$MSG"; }
git pull -q --rebase --autostash   # bring the API commit down; the working tree already matches it

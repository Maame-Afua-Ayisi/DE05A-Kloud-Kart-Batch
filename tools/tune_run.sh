#!/usr/bin/env bash
# One tuning experiment: full rebuild into a scratch namespace, timed, plus a
# history-server stage report.   tools/tune_run.sh <label> ["k=v;k=v" spark overrides]
# Results: work/evidence/tuning/<label>.{log,md} and timings.jsonl
set -euo pipefail
cd "$(dirname "$0")/.."
L=$1; CONF=${2:-}
mkdir -p work/evidence/tuning && chown -R 1000:100 work/evidence
S=$(date +%s.%N)
KK_NAMESPACE=${KK_NAMESPACE:-kk_tune} KK_SPARK_CONF="$CONF" ./kloudkart rebuild --full > "work/evidence/tuning/$L.log" 2>&1 \
  && st=ok || st=failed
W=$(echo "$(date +%s.%N) - $S" | bc)
echo "{\"label\": \"$L\", \"conf\": \"$CONF\", \"status\": \"$st\", \"wall_seconds\": $W, \"git\": \"$(git rev-parse --short HEAD)$(git diff --quiet -- work/pipeline || echo +dirty)\"}" \
  >> work/evidence/tuning/timings.jsonl
for i in $(seq 60); do python3 tools/stage_report.py --app-name kk-rebuild-full --out "work/evidence/tuning/$L.md" >/dev/null 2>&1 && break; sleep 5; done
# not timed: keep the scratch namespace from filling the disk (incident 2026-12-13, docs/postmortems/)
KK_NAMESPACE=${KK_NAMESPACE:-kk_tune} ./kloudkart maintenance --tables events,order_lines,daily_category_metrics,promo_performance \
  --skip-compaction --skip-orphans --expire-older-than-days 0 --retain-last 1 > /dev/null 2>&1 || true
echo "$L $st ${W}s"; grep "^Totals" "work/evidence/tuning/$L.md"

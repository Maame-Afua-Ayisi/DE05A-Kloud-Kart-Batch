#!/usr/bin/env bash
# Fair A/B of the full rebuild: code before write-audit-publish (commit 1a3ba1c,
# exported to work/experiments/pre_wap_jobs/) against the current code, run
# alternately back to back so both see the same machine state. Warm runs only.
#   git archive 1a3ba1c work/jobs | tar -x -C work/experiments/pre_wap_jobs --strip-components=2   (once)
#   TAG=v3 tools/ab_wap.sh [pairs]
#   MONTH=2025-12 TAG=m tools/ab_wap.sh 3                       # one-month reprocess instead of --full
#   KK_NAMESPACE=kk_3x KK_DATA_ROOT=... MONTH=2025-12 TAG=m3x tools/ab_wap.sh 3
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=work/evidence/wap/ab; mkdir -p $OUT && chown -R 1000:100 work/evidence
envs=(); for v in KK_DATA_ROOT KK_NAMESPACE; do [[ -n "${!v:-}" ]] && envs+=(-e "$v=${!v}"); done
if [[ -n "${MONTH:-}" ]]; then ARGS=(--month "$MONTH"); K=month_$MONTH; else ARGS=(--full); K=full; fi
for p in $(seq "${1:-3}"); do
  for v in pre_wap wap; do
    free=$(df -BG --output=avail / | tail -1 | tr -dc 0-9)   # each full run keeps a ~2 GB snapshot and needs ~10 GB of shuffle
    if (( free < ${MIN_FREE_GB:-15} )); then echo "only ${free} GB free (< ${MIN_FREE_GB:-15}): expire old benchmark snapshots first (runbook §0)"; exit 1; fi
    [[ $v == pre_wap ]] && J=/home/jovyan/work/experiments/pre_wap_jobs/rebuild.py || J=/home/jovyan/work/pipeline/commands/rebuild.py
    L=${K}_${v}${TAG:+_$TAG}_pair$p   # TAG=... keeps an earlier A/B from being overwritten
    S=$(date +%s.%N); docker compose exec -T "${envs[@]}" spark spark-submit "$J" "${ARGS[@]}" > $OUT/$L.log 2>&1 && st=ok || st=failed
    W=$(echo "$(date +%s.%N) - $S" | bc)
    echo "{\"label\": \"$L\", \"status\": \"$st\", \"wall_seconds\": $W, \"git\": \"$(git rev-parse --short HEAD)\"}" >> $OUT/timings.jsonl
    APP=$(docker compose exec -T spark bash -c "ls -t /home/jovyan/lake/spark-events | head -1" | grep -o 'local-[0-9]*')
    for k in $(seq 60); do python3 tools/stage_report.py --app-id "$APP" --out $OUT/$L.md >/dev/null 2>&1 && break; sleep 5; done
    echo "$L $st ${W}s"
  done
done

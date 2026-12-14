#!/usr/bin/env bash
# Final measurements of the published pipeline (namespace kk), per the learning
# path's method: 1 cold run (container restarted, OS page cache dropped) then 3
# warm runs back to back. Nothing else runs meanwhile.
#   tools/final_runs.sh full [runs...]            # ./kk rebuild --full  (default: cold warm1 warm2 warm3)
#   tools/final_runs.sh month 2025-12 [runs...]   # ./kk rebuild --month
#   TAG=after_reorder tools/final_runs.sh full     # labels full_after_reorder_cold, ...
set -euo pipefail
cd "$(dirname "$0")/.."
KIND=$1; M=""; [[ $KIND == month ]] && { M=$2; shift; }; shift
RUNS=${*:-cold warm1 warm2 warm3}
OUT=work/evidence/final; mkdir -p $OUT && chown -R 1000:100 work/evidence
for i in $RUNS; do
  free=$(df -BG --output=avail / | tail -1 | tr -dc 0-9)   # each full run keeps a ~2 GB snapshot and needs ~10 GB of shuffle
  if (( free < ${MIN_FREE_GB:-15} )); then echo "only ${free} GB free (< ${MIN_FREE_GB:-15}): expire old benchmark snapshots first (runbook §0)"; exit 1; fi
  if [[ $i == cold ]]; then
    docker compose restart spark >/dev/null 2>&1
    until docker compose exec -T spark true 2>/dev/null; do sleep 2; done
    sync; echo 3 > /proc/sys/vm/drop_caches
  fi
  L="${KIND}${M:+_$M}${TAG:+_$TAG}_$i"   # TAG=... keeps an earlier set of runs from being overwritten
  if [[ $KIND == full ]]; then
    S=$(date +%s.%N); ./kk rebuild --full > $OUT/$L.log 2>&1 && st=ok || st=failed
  else
    S=$(date +%s.%N); ./kk rebuild --month "$M" > $OUT/$L.log 2>&1 && st=ok || st=failed
  fi
  W=$(echo "$(date +%s.%N) - $S" | bc)
  echo "{\"label\": \"$L\", \"status\": \"$st\", \"wall_seconds\": $W, \"git\": \"$(git rev-parse --short HEAD)\"}" >> $OUT/timings.jsonl
  APP=$(docker compose exec -T spark bash -c "ls -t /home/jovyan/lake/spark-events | head -1" | grep -o 'local-[0-9]*')
  for k in $(seq 60); do python3 tools/stage_report.py --app-id "$APP" --out $OUT/$L.md >/dev/null 2>&1 && break; sleep 5; done
  echo "$L $st ${W}s"
done

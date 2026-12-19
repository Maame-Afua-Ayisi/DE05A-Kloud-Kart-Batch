#!/usr/bin/env bash
# Final measurements of the published pipeline (namespace kk), per the learning
# path's method: 1 cold run (container restarted, OS page cache dropped) then 3
# warm runs back to back. Nothing else runs meanwhile.
#   tools/final_runs.sh full [runs...]            # ./kloudkart rebuild --full  (default: cold warm1 warm2 warm3)
#   tools/final_runs.sh month 2025-12 [runs...]   # ./kloudkart rebuild --month
#   TAG=after_reorder tools/final_runs.sh full     # labels full_after_reorder_cold, ...
#   OUT=work/evidence/local/final ...              # evidence folder (default work/evidence/final)
#   KK_NAMESPACE / KK_DATA_ROOT are passed through ./kloudkart (3x: kk_3x, history,scale_2.0).
# Runs on a Linux host (as in the cloud session) and on Windows Git Bash + Docker Desktop:
# - the page cache dropped is the one the containers read through: the host's on Linux,
#   Docker Desktop's VM otherwise (from a privileged one-off container; it shares the VM's kernel);
# - free disk is the smaller of the host's (where Docker Desktop's disk image grows) and Docker's.
set -euo pipefail
cd "$(dirname "$0")/.."
export MSYS_NO_PATHCONV=1
KIND=$1; M=""; [[ $KIND == month ]] && { M=$2; shift; }; shift
RUNS=${*:-cold warm1 warm2 warm3}
OUT=${OUT:-work/evidence/final}; mkdir -p "$OUT"
[[ $(id -u) == 0 ]] && chown -R 1000:100 work/evidence
export HISTORY_PORT=${HISTORY_PORT:-$(grep -E '^HISTORY_PORT=' .env 2>/dev/null | cut -d= -f2)}
export HISTORY_PORT=${HISTORY_PORT:-18080}
PY=python3; $PY -c 'pass' 2>/dev/null || PY=python
IMAGE=$(docker inspect -f '{{.Config.Image}}' "$(docker compose ps -q spark)")

free_gb() {
  local h d
  h=$(df -BG --output=avail . | tail -1 | tr -dc 0-9)
  d=$(docker compose exec -T spark df -BG --output=avail /home/jovyan/lake | tail -1 | tr -dc 0-9)
  echo $(( h < d ? h : d ))
}
drop_caches() {
  sync
  if [[ -w /proc/sys/vm/drop_caches ]]; then echo 3 > /proc/sys/vm/drop_caches; echo host
  else docker run --rm --privileged --user 0 --entrypoint sh "$IMAGE" -c 'sync; echo 3 > /proc/sys/vm/drop_caches' && echo docker-vm
  fi
}

for i in $RUNS; do
  free=$(free_gb)   # each full run keeps a ~2 GB snapshot (5.4 GB at 3x) and needs ~10 GB of shuffle (~29 GB at 3x)
  if (( free < ${MIN_FREE_GB:-15} )); then echo "only ${free} GB free (< ${MIN_FREE_GB:-15}): expire old benchmark snapshots first (runbook §0)"; exit 1; fi
  cache=none
  if [[ $i == cold ]]; then
    docker compose restart spark >/dev/null 2>&1
    until docker compose exec -T spark true 2>/dev/null; do sleep 2; done
    cache=$(drop_caches)
  fi
  L="${KIND}${M:+_$M}${TAG:+_$TAG}_$i"   # TAG=... keeps an earlier set of runs from being overwritten
  if [[ $KIND == full ]]; then
    S=$(date +%s.%N); ./kloudkart rebuild --full > "$OUT/$L.log" 2>&1 && st=ok || st=failed
  else
    S=$(date +%s.%N); ./kloudkart rebuild --month "$M" > "$OUT/$L.log" 2>&1 && st=ok || st=failed
  fi
  W=$(awk -v s="$S" -v e="$(date +%s.%N)" 'BEGIN{printf "%.3f", e-s}')
  echo "{\"label\": \"$L\", \"status\": \"$st\", \"wall_seconds\": $W, \"git\": \"$(git rev-parse --short HEAD)\", \"namespace\": \"${KK_NAMESPACE:-kk}\", \"cache_dropped\": \"$cache\", \"free_gb_before\": $free, \"finished_utc\": \"$(date -u +%FT%TZ)\"}" >> "$OUT/timings.jsonl"
  APP=$(docker compose exec -T spark bash -c "ls -t /home/jovyan/lake/spark-events | head -1" | grep -o 'local-[0-9]*')
  for k in $(seq 60); do $PY tools/stage_report.py --app-id "$APP" --out "$OUT/$L.md" >/dev/null 2>&1 && break; sleep 5; done
  echo "$L $st ${W}s"
  [[ $st == ok ]] || exit 1
done

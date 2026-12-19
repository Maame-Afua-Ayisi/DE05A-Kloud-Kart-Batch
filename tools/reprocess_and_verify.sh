#!/usr/bin/env bash
# Time a single-month reprocess and verify it against the state before it.
#   tools/reprocess_and_verify.sh 2025-11 [label]
set -euo pipefail
cd "$(dirname "$0")/.."
M=$1; L=${2:-$1}; NS=${KK_NAMESPACE:-kk}
snap() { ./kloudkart sql "SELECT snapshot_id FROM lake.$NS.$1.refs WHERE name = 'main'" 2>/dev/null \
         | grep -E '^\|[0-9]' | tr -d '| '; }
ES=$(snap events); OS=$(snap order_lines)
mkdir -p work/evidence/month_reprocess && chown -R 1000:100 work/evidence
S=$(date +%s.%N)
./kloudkart rebuild --month "$M" > "work/evidence/month_reprocess/rebuild_$L.log" 2>&1
W=$(echo "$(date +%s.%N) - $S" | bc)
echo "{\"month\": \"$M\", \"label\": \"$L\", \"wall_seconds\": $W}" >> work/evidence/month_reprocess/timings.jsonl
grep -E "^\[" "work/evidence/month_reprocess/rebuild_$L.log"
echo "WALL_SECONDS=$W"
docker compose exec -T spark spark-submit /home/jovyan/work/pipeline/checks/verify_month.py --month "$M" \
  --events-snap "$ES" --orders-snap "$OS" 2>/dev/null

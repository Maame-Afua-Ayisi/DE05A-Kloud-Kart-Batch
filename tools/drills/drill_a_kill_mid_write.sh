#!/usr/bin/env bash
# REHEARSAL of drill A: a job killed mid-write. Kills the Spark driver (kill -9,
# like an OOM kill or a container restart) while the events overwrite of a
# month reprocess is running, then records what the tables and run log show.
#   tools/drills/drill_a_kill_mid_write.sh 2025-12
set -euo pipefail
cd "$(dirname "$0")/../.."
M=${1:-2025-12}; OUT=work/evidence/drills/a_kill_mid_write; mkdir -p $OUT && chown -R 1000:100 work/evidence
q() { ./kloudkart sql "$@" 2>/dev/null | grep "|"; }
state() {
  echo "## $1 ($(date -u +%FT%TZ))"
  q "SELECT 'events' t, snapshot_id, committed_at FROM (SELECT * FROM lake.kk.events.snapshots ORDER BY committed_at DESC LIMIT 1) UNION ALL SELECT 'order_lines', snapshot_id, committed_at FROM (SELECT * FROM lake.kk.order_lines.snapshots ORDER BY committed_at DESC LIMIT 1)"
  q "SELECT count(*) rows_in_month, count(DISTINCT event_id) ids FROM lake.kk.events WHERE event_ts >= TIMESTAMP '$M-01 00:00:00' AND event_ts < TIMESTAMP '$M-01 00:00:00' + INTERVAL 1 MONTH"
  q "SELECT run_id, status, started_at, finished_at FROM lake.kk.pipeline_runs ORDER BY started_at DESC LIMIT 3"
  echo "parquet files on disk under kk/events/data: $(docker compose exec -T spark bash -c 'find /home/jovyan/lake/warehouse/kk/events/data -name "*.parquet" | wc -l')"
}
state "BEFORE" | tee $OUT/state.md
./kloudkart rebuild --month "$M" > $OUT/killed_run.log 2>&1 &
# wait until the events overwrite is actually writing files (Spark UI job named overwrite, tasks done > 0)
for i in $(seq 600); do
  r=$(curl -s localhost:4040/api/v1/applications 2>/dev/null | python3 -c "import sys,json;print(json.load(sys.stdin)[0]['id'])" 2>/dev/null || true)
  if [[ -n "$r" ]] && curl -s "localhost:4040/api/v1/applications/$r/jobs?status=running" | python3 -c "
import sys,json; j=json.load(sys.stdin); sys.exit(0 if any('overwrite' in x['name'] and x['numCompletedTasks']>0 for x in j) else 1)"; then break; fi
  sleep 1
done
echo "killing driver at $(date -u +%FT%TZ) during: $(curl -s "localhost:4040/api/v1/applications/$r/jobs?status=running" | python3 -c "import sys,json;print([(x['name'],x['numCompletedTasks'],x['numTasks']) for x in json.load(sys.stdin)])")" | tee -a $OUT/state.md
docker compose exec -T spark pkill -9 -f org.apache.spark.deploy.SparkSubmit || true
wait || true
sleep 3
state "AFTER KILL" | tee -a $OUT/state.md

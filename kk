#!/usr/bin/env bash
# One entry point for every job, run inside the pinned Spark container.
#   ./kk rebuild --full            rebuild the whole curated history
#   ./kk rebuild --month 2025-11   reprocess one month only
#   ./kk corrections [--file F]    apply a Finance correction list
#   ./kk maintenance [...]         compaction / expiry / orphan clean-up
#   ./kk change-requests           one-off: the mid-lab schema + partition change
#   ./kk summaries                 recompute promo_performance + daily metrics (after a rollback)
#   ./kk sql "SELECT ..."          ad-hoc Spark SQL against the lake catalog
#   ./kk diagnose [--root R]       profile the raw exports
#   ./kk test                      unit tests
# KK_DATA_ROOT / KK_NAMESPACE / KK_LATE_DAYS / KK_SPARK_CONF are passed through.
set -euo pipefail
cd "$(dirname "$0")"
job="${1:?usage: ./kk <job> [args]}"; shift || true
envs=()
for v in KK_DATA_ROOT KK_NAMESPACE KK_LATE_DAYS KK_SPARK_CONF; do
  [[ -n "${!v:-}" ]] && envs+=(-e "$v=${!v}")
done
case "$job" in
  test) exec docker compose exec -T "${envs[@]}" spark bash -c 'cd /home/jovyan/work && python -m pytest -q tests' ;;
  rebuild|maintenance|diagnose|sql) script="$job" ;;
  corrections) script=apply_corrections ;;
  summaries) script=summaries ;;
  change-requests) script=change_requests ;;
  *) echo "unknown job $job" >&2; exit 2 ;;
esac
exec docker compose exec -T "${envs[@]}" spark spark-submit /home/jovyan/work/jobs/"$script".py "$@"

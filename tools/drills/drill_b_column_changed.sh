#!/usr/bin/env bash
# REHEARSAL of drill B: a column changed in a new export. Builds a drill data
# root in OUR folder (/home/jovyan/data/drill_b): symlinks to the generator's
# folders (read-only use) plus one NEW arrival folder holding a copy of a real
# platform file with `event_type` renamed to `event_name`. The generator's
# files are not touched. Then runs the month that would pick the file up.
#   tools/drills/drill_b_column_changed.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=work/evidence/drills/b_column_changed; mkdir -p $OUT && chown -R 1000:100 work/evidence
docker compose exec -T -u jovyan spark python - <<'PY'
import os, glob, pyarrow.parquet as pq
src, dst = "/home/jovyan/data/history", "/home/jovyan/data/drill_b"
os.makedirs(f"{dst}/clickstream", exist_ok=True)
for top in ("orders", "reference", "corrections"):
    if not os.path.exists(f"{dst}/{top}"): os.symlink(f"{src}/{top}", f"{dst}/{top}")
for d in glob.glob(f"{src}/clickstream/*"):
    link = f"{dst}/clickstream/{os.path.basename(d)}"
    if not os.path.exists(link): os.symlink(d, link)
# the "new export": a real platform file, with one column renamed
f = sorted(glob.glob(f"{src}/clickstream/ingest_date=2026-09-30/*.parquet"))[0]
t = pq.ParquetFile(f).read()   # the file only: read_table would add the ingest_date folder column
t = t.rename_columns(["event_name" if c == "event_type" else c for c in t.column_names])
# The new arrival gets a folder the generator did NOT write (2026-10-01..03 exist in the history; a folder
# of the same name here would be a symlink, and writing into it would write into the raw exports:
# incident 2026-12-14). 2026-10-06 is still inside September's 7-day late window.
new_dir = f"{dst}/clickstream/ingest_date=2026-10-06"
assert not os.path.exists(f"{src}/clickstream/ingest_date=2026-10-06"), "drill folder name exists in the raw history"
assert not os.path.lexists(new_dir), "drill folder already exists: remove /home/jovyan/data/drill_b first"
os.makedirs(new_dir)
out = f"{new_dir}/part-00000-v2.parquet"
assert os.path.realpath(out).startswith(os.path.realpath(dst) + "/"), f"refusing to write outside {dst}: {out}"
pq.write_table(t, out)
print("drill file from", f, "rows", t.num_rows, "columns", t.column_names)
PY
q() { ./kloudkart sql "$@" 2>/dev/null | grep "|"; }
snaps() { q "SELECT 'events' t, snapshot_id, committed_at FROM (SELECT * FROM lake.kk.events.snapshots ORDER BY committed_at DESC LIMIT 1) UNION ALL SELECT 'products', snapshot_id, committed_at FROM (SELECT * FROM lake.kk.products.snapshots ORDER BY committed_at DESC LIMIT 1) UNION ALL SELECT 'promotions', snapshot_id, committed_at FROM (SELECT * FROM lake.kk.promotions.snapshots ORDER BY committed_at DESC LIMIT 1)"; }
{ echo "## BEFORE"; snaps; } | tee $OUT/state.md
KK_DATA_ROOT=/home/jovyan/data/drill_b ./kloudkart rebuild --month 2026-09 > $OUT/run.log 2>&1 && echo "run: ok" || echo "run: FAILED (exit $?)" | tee -a $OUT/state.md
grep -A12 "SCHEMA CONTRACT\|PreflightFailure\|ContractViolation" $OUT/run.log | grep -v "^\s*at " | head -20 | tee -a $OUT/state.md
{ echo "## AFTER"; snaps; q "SELECT run_id, status, substr(get_json_object(detail,'$.error'),1,300) err FROM lake.kk.pipeline_runs ORDER BY started_at DESC LIMIT 2"; } | tee -a $OUT/state.md

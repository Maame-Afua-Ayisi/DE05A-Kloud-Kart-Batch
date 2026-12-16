"""Prove a single-month reprocess gives the same rows as the full rebuild and
leaves every other month untouched.

    spark-submit verify_month.py --month 2025-11 --events-snap <id> --orders-snap <id>

The snapshot ids are the tables' current snapshots taken *before* the month
was reprocessed (./kloudkart sql "SELECT snapshot_id FROM lake.kk.events.snapshots ...").
Checks, per table:
  1. rows of the month at the old snapshot EXCEPT ALL rows now  = 0, and vice versa;
  2. data files of every other month are the very same files (no rewrite).
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # work/pipeline
from kloudkart import config  # noqa: E402
from kloudkart.ingest import sources  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--month", required=True)
ap.add_argument("--events-snap", required=True)
ap.add_argument("--orders-snap", required=True)
a = ap.parse_args()
s = config.Settings()
spark = config.spark_session("kk-verify-month")
lo, hi = sources._month_bounds(a.month)
res = {"month": a.month}
for table, col, snap, skip in (("events", "event_ts", a.events_snap, []),
                               ("order_lines", "order_ts", a.orders_snap, [])):
    t = s.t(table)
    cond = f"{col} >= TIMESTAMP '{lo} 00:00:00' AND {col} < TIMESTAMP '{hi} 00:00:00'"
    old = spark.sql(f"SELECT * FROM {t} VERSION AS OF {snap} WHERE {cond}")
    new = spark.sql(f"SELECT * FROM {t} WHERE {cond}")
    cols = [c for c in old.columns if c not in skip]
    r = {"rows_before": old.count(), "rows_after": new.count(),
         "only_before": old.select(cols).exceptAll(new.select(cols)).count(),
         "only_after": new.select(cols).exceptAll(old.select(cols)).count()}
    # files outside the month: identical sets?
    f_old = spark.sql(f"SELECT file_path FROM {t}.files VERSION AS OF {snap} "
                      f"WHERE NOT (readable_metrics.{col}.lower_bound >= TIMESTAMP '{lo} 00:00:00' "
                      f"AND readable_metrics.{col}.upper_bound < TIMESTAMP '{hi} 00:00:00')")
    f_new = spark.sql(f"SELECT file_path FROM {t}.files "
                      f"WHERE NOT (readable_metrics.{col}.lower_bound >= TIMESTAMP '{lo} 00:00:00' "
                      f"AND readable_metrics.{col}.upper_bound < TIMESTAMP '{hi} 00:00:00')")
    r["other_month_files_before"] = f_old.count()
    r["other_month_files_changed"] = f_old.exceptAll(f_new).count() + f_new.exceptAll(f_old).count()
    r["identical"] = r["only_before"] == 0 and r["only_after"] == 0 and r["other_month_files_changed"] == 0
    res[table] = r
print(json.dumps(res, indent=1))
os.makedirs("/home/jovyan/work/evidence/month_reprocess", exist_ok=True)
with open(f"/home/jovyan/work/evidence/month_reprocess/verify_{a.month}.json", "w") as f:
    json.dump(res, f, indent=1)
if not all(res[t]["identical"] for t in ("events", "order_lines")):
    sys.exit("MONTH REPROCESS DIFFERS FROM FULL REBUILD")

"""Table maintenance: compaction, manifest rewrite, snapshot expiry, orphan clean-up.

    spark-submit work/pipeline/commands/maintenance.py [--tables events,order_lines] [--where "..."]
        [--expire-older-than-days 7] [--retain-last 10] [--orphan-older-than-hours 72] [--dry-run]

Order matters: compact first (creates a snapshot that replaces small files),
then expire old snapshots (makes the replaced files unreferenced and deletes
them), then remove orphans (files no snapshot ever referenced, e.g. left by a
killed write). Tags (fc-*-before/after, known-good-*) are never expired.

SAFETY: orphan clean-up deletes any file not referenced by table metadata and
older than the cut-off. A write in progress has unreferenced files, so the
cut-off must be longer than any job can run. Iceberg's procedure refuses
anything under 24 h; this job refuses it too, with an explanation, and also
refuses while a run that started before the cut-off is still RUNNING.
Orphans left by a killed write are harmless (no snapshot references them) and
go at the next scheduled run once they are older than the cut-off
(docs/runbooks/recovery.md).
"""
import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # work/pipeline
from kloudkart import config  # noqa: E402
from kloudkart.runlog import RunLog  # noqa: E402

SMALL = 1024 * 1024    # the raw microbatch problem: files under 1 MiB
# Compaction scope. Iceberg's rewrite_data_files also selects every file written
# under an OLDER partition spec, so an unscoped run re-lays out the whole history
# after a partition change (it did once: docs/decisions/ADR-002, "what went wrong").
# By default only recent partitions of the time-partitioned tables are compacted;
# a wider rewrite must be asked for with --where.
TIME_COLUMN = {"events": "event_ts", "order_lines": "order_ts", "daily_category_metrics": "day"}


def stats(spark, t):
    f = spark.sql(f"""SELECT count(*) files, coalesce(sum(file_size_in_bytes),0) bytes,
                      coalesce(sum(CASE WHEN file_size_in_bytes < {SMALL} THEN 1 ELSE 0 END),0) small_files,
                      coalesce(sum(record_count),0) records,
                      coalesce(percentile(file_size_in_bytes, 0.5),0) median_file_bytes FROM {t}.files""").first().asDict()
    f["snapshots"] = spark.sql(f"SELECT count(*) FROM {t}.snapshots").first()[0]
    f["manifests"] = spark.sql(f"SELECT count(*) FROM {t}.manifests").first()[0]
    f["all_data_files_any_snapshot"] = spark.sql(f"SELECT count(DISTINCT file_path) FROM {t}.all_data_files").first()[0]
    loc = spark.sql(f"DESCRIBE TABLE EXTENDED {t}").where("col_name = 'Location'").first()[1]
    loc = loc.replace("file:", "")
    n, b = 0, 0
    for dp, _, fs in os.walk(os.path.join(loc, "data")):
        for x in fs:
            if x.endswith(".parquet"):
                n += 1
                b += os.path.getsize(os.path.join(dp, x))
    f["parquet_files_on_disk"], f["bytes_on_disk"] = n, b
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", default="events,order_lines,daily_category_metrics,promo_performance,"
                                        "pipeline_runs,reconciliation,finance_corrections,products,promotions")
    ap.add_argument("--where", help="compact only rows matching this predicate (e.g. one month); "
                                    "overrides --since-days")
    ap.add_argument("--since-days", type=int, default=35,
                    help="time-partitioned tables: compact only the last N days of data (default 35)")
    ap.add_argument("--expire-older-than-days", type=float, default=7)
    ap.add_argument("--retain-last", type=int, default=10)
    ap.add_argument("--orphan-older-than-hours", type=float, default=72)
    ap.add_argument("--dry-run", action="store_true", help="report what would be removed, change nothing")
    ap.add_argument("--skip-compaction", action="store_true")
    ap.add_argument("--skip-orphans", action="store_true")
    ap.add_argument("--rewrite-all", action="store_true",
                    help="rewrite every file matching --where, e.g. to move old-spec files to the current "
                         "partition spec (docs/decisions/ADR-002)")
    a = ap.parse_args()
    s = config.Settings()
    spark = config.spark_session("kk-maintenance")
    run = RunLog(spark, s, "maintenance", a.tables).start()
    report = {}
    try:
        if not a.skip_orphans:
            if a.orphan_older_than_hours < 24:
                raise SystemExit("orphan cut-off under 24 h refused: a running write's files are unreferenced "
                                 "until it commits. Orphans are harmless; let the scheduled run remove them "
                                 "(docs/runbooks/recovery.md), or use --skip-orphans.")
            running = spark.sql(f"""SELECT run_id FROM {s.t('pipeline_runs')} GROUP BY run_id
                HAVING max(CASE WHEN status != 'RUNNING' THEN 1 ELSE 0 END) = 0
                   AND min(started_at) < current_timestamp() - INTERVAL {int(a.orphan_older_than_hours)} HOURS
                """).collect()
            others = [r.run_id for r in running if r.run_id != run.run_id]
            if others:
                raise RuntimeError(f"runs {others} started before the orphan cut-off and never finished: "
                                   "confirm they are dead and mark them ABANDONED first (docs/runbooks/recovery.md)")
        now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
        for name in a.tables.split(","):
            t = s.t(name)
            ident = t   # fully qualified: lake.<ns>.<table>
            r = {"before": stats(spark, t)}
            if not a.skip_compaction and not a.dry_run:
                opts = ("map('rewrite-all','true')" if a.rewrite_all
                        else "map('min-input-files','2','partial-progress.enabled','true')")
                pred = a.where
                if pred is None and name in TIME_COLUMN:
                    hi = spark.sql(f"SELECT max({TIME_COLUMN[name]}) FROM {t}").first()[0]
                    if hi is not None:
                        lo = hi - dt.timedelta(days=a.since_days)
                        pred = f"{TIME_COLUMN[name]} >= TIMESTAMP '{lo:%Y-%m-%d} 00:00:00'"
                r["compaction_scope"] = pred or "whole table"
                where = ", where => '" + pred.replace("'", "''") + "'" if pred else ""
                r["rewrite_data_files"] = spark.sql(
                    f"CALL lake.system.rewrite_data_files(table => '{ident}', strategy => 'binpack', "
                    f"options => {opts}{where})").first().asDict()
                r["rewrite_manifests"] = spark.sql(
                    f"CALL lake.system.rewrite_manifests('{ident}')").first().asDict()
            cut = now - dt.timedelta(days=a.expire_older_than_days)
            if not a.dry_run:
                r["expire_snapshots"] = spark.sql(
                    f"CALL lake.system.expire_snapshots(table => '{ident}', older_than => TIMESTAMP "
                    f"'{cut:%Y-%m-%d %H:%M:%S}', retain_last => {a.retain_last})").first().asDict()
            ocut = now - dt.timedelta(hours=a.orphan_older_than_hours)
            orphans = [] if a.skip_orphans else spark.sql(
                f"CALL lake.system.remove_orphan_files(table => '{ident}', older_than => TIMESTAMP "
                f"'{ocut:%Y-%m-%d %H:%M:%S}', dry_run => {str(a.dry_run).lower()})").collect()
            r["orphan_files" + ("_would_remove" if a.dry_run else "_removed")] = len(orphans)
            r["orphan_examples"] = [o[0] for o in orphans[:5]]
            r["after"] = stats(spark, t)
            report[name] = r
            b, af = r["before"], r["after"]
            print(f"[maint] {name:<24} files {b['files']:>6}->{af['files']:<6} small {b['small_files']:>6}->"
                  f"{af['small_files']:<6} snapshots {b['snapshots']:>4}->{af['snapshots']:<4} disk "
                  f"{b['parquet_files_on_disk']:>6}->{af['parquet_files_on_disk']:<6} files "
                  f"{b['bytes_on_disk'] / 2**20:,.0f}->{af['bytes_on_disk'] / 2**20:,.0f} MiB; orphans "
                  f"{len(orphans)}", flush=True)
        run.detail["report"] = report
        os.makedirs("/home/jovyan/work/evidence/maintenance", exist_ok=True)
        with open(f"/home/jovyan/work/evidence/maintenance/{run.run_id}.json", "w") as f:
            json.dump(report, f, indent=1, default=str)
        run.succeed()
    except BaseException as e:
        run.fail(e)
        raise


if __name__ == "__main__":
    main()

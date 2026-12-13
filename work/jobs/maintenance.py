"""Table maintenance: compaction, manifest rewrite, snapshot expiry, orphan clean-up.

    spark-submit work/jobs/maintenance.py [--tables events,order_lines] [--where "..."]
        [--expire-older-than-days 7] [--retain-last 10] [--orphan-older-than-hours 72] [--dry-run]

Order matters: compact first (creates a snapshot that replaces small files),
then expire old snapshots (makes the replaced files unreferenced and deletes
them), then remove orphans (files no snapshot ever referenced, e.g. left by a
killed write). Tags (fc-*-before/after, known-good-*) are never expired.

SAFETY: orphan clean-up deletes any file not referenced by table metadata and
older than the cut-off. A write in progress has unreferenced files, so never
run it with a cut-off shorter than the longest job while a job might be
running: check kk.pipeline_runs for RUNNING rows first (runbooks/recovery.md).
"""
import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kk import config  # noqa: E402
from kk.runlog import RunLog  # noqa: E402

SMALL = 32 * 1024 * 1024


def stats(spark, t):
    f = spark.sql(f"""SELECT count(*) files, coalesce(sum(file_size_in_bytes),0) bytes,
                      coalesce(sum(CASE WHEN file_size_in_bytes < {SMALL} THEN 1 ELSE 0 END),0) small_files,
                      coalesce(sum(record_count),0) records FROM {t}.files""").first().asDict()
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
                                        "pipeline_runs,reconciliation,finance_corrections")
    ap.add_argument("--where", help="compact only rows matching this predicate (e.g. one month)")
    ap.add_argument("--expire-older-than-days", type=float, default=7)
    ap.add_argument("--retain-last", type=int, default=10)
    ap.add_argument("--orphan-older-than-hours", type=float, default=72)
    ap.add_argument("--dry-run", action="store_true", help="report what would be removed, change nothing")
    ap.add_argument("--skip-compaction", action="store_true")
    a = ap.parse_args()
    s = config.Settings()
    spark = config.spark_session("kk-maintenance")
    run = RunLog(spark, s, "maintenance", a.tables).start()
    report = {}
    try:
        running = spark.sql(f"""SELECT run_id FROM {s.t('pipeline_runs')} GROUP BY run_id
                                HAVING max(CASE WHEN status != 'RUNNING' THEN 1 ELSE 0 END) = 0
                                   AND max(started_at) > current_timestamp() - INTERVAL 6 HOURS""").collect()
        others = [r.run_id for r in running if r.run_id != run.run_id]
        if others and a.orphan_older_than_hours < 6 and not a.dry_run:
            raise RuntimeError(f"runs still RUNNING {others}: refusing a short orphan cut-off")
        now = dt.datetime.utcnow()
        for name in a.tables.split(","):
            t = s.t(name)
            ident = f"{s.namespace}.{name}"
            r = {"before": stats(spark, t)}
            if not a.skip_compaction and not a.dry_run:
                opts = "map('min-input-files','2','partial-progress.enabled','true')"
                where = f", where => '{a.where}'" if a.where else ""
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
            orphans = spark.sql(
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

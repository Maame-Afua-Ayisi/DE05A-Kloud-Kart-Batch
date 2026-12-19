"""One-off: apply the two mid-lab change requests to the EXISTING tables.

  CR-1 Finance: every corrected line must say why  -> order_lines.correction_reason
  CR-2 Adwoa:   last-90-days queries by day/category -> events partitioned by day
                                                        from now on (spec evolution)

Both are metadata changes (ALTER); no existing data file is rewritten by them.
The only data rewrite is the back-fill of the reason onto the lines that were
already corrected, which touches only the files holding those lines.
Evidence: work/evidence/change_requests/<run>.json. Safe to run twice.

    ./kloudkart change-requests
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # work/pipeline
from kloudkart import config  # noqa: E402
from kloudkart.publish import tables  # noqa: E402
from kloudkart.runlog import RunLog  # noqa: E402

TAG = "cr-2026-12"


def state(spark, s, name):
    t = s.t(name)
    snap = spark.sql(f"SELECT snapshot_id FROM {t}.snapshots ORDER BY committed_at DESC LIMIT 1").first()
    files = spark.sql(f"SELECT spec_id, count(*) n, sum(record_count) rows FROM {t}.files GROUP BY spec_id").collect()
    return {"snapshot": snap.snapshot_id if snap else None, "columns": spark.table(t).columns,
            "partition_spec": tables.partition_spec(spark, t),
            "files_by_spec": {str(r.spec_id): {"files": r.n, "rows": int(r.rows)} for r in files},
            "file_paths": sorted(r.file_path for r in spark.sql(f"SELECT file_path FROM {t}.files").collect())}


def tag(spark, t, name):
    spark.sql(f"ALTER TABLE {t} CREATE TAG IF NOT EXISTS `{name}` RETAIN 3650 DAYS")


def main():
    s = config.Settings()
    spark = config.spark_session("kk-change-requests")
    for stmt in tables.ddl(s):          # tables must exist; migrations NOT applied yet
        spark.sql(stmt)
    run = RunLog(spark, s, "change_requests", TAG).start()
    ev = {"run_id": run.run_id, "namespace": s.namespace}
    try:
        names = ["events", "order_lines"]
        ev["before"] = {n: state(spark, s, n) for n in names}
        for n in names:
            tag(spark, s.t(n), f"{TAG}-before")
        ev["migrations_applied"] = tables.migrate(spark, s)
        ev["after_alter"] = {n: state(spark, s, n) for n in names}

        # Back-fill CR-1 onto lines corrected before the column existed.
        ol, fc = s.t("order_lines"), s.t("finance_corrections")
        spark.sql(f"""
            MERGE INTO {ol} t
            USING (SELECT order_id, line_no, reason FROM {fc} WHERE outcome = 'applied') c
            ON t.order_id = c.order_id AND t.line_no = c.line_no
               AND t.correction_raised_on IS NOT NULL AND t.correction_reason IS NULL
            WHEN MATCHED THEN UPDATE SET t.correction_reason = c.reason""")
        last = spark.sql(f"SELECT snapshot_id, operation, summary FROM {ol}.snapshots "
                         "ORDER BY committed_at DESC LIMIT 1").first()
        ev["backfill_commit"] = {"snapshot": last.snapshot_id, "operation": last.operation,
                                 "summary": dict(last.summary)}
        for n in names:
            tag(spark, s.t(n), f"{TAG}-after")
        ev["after"] = {n: state(spark, s, n) for n in names}

        # ---- checks
        chk = {}
        chk["corrected_lines"] = spark.table(ol).where("correction_raised_on IS NOT NULL").count()
        chk["corrected_without_reason"] = spark.table(ol).where(
            "correction_raised_on IS NOT NULL AND correction_reason IS NULL").count()
        chk["reason_without_correction"] = spark.table(ol).where(
            "correction_raised_on IS NULL AND correction_reason IS NOT NULL").count()
        chk["reasons"] = {r[0]: r[1] for r in spark.table(ol).where("correction_reason IS NOT NULL")
                          .groupBy("correction_reason").count().collect()}
        cols = [c for c in spark.table(ol).columns if c != "correction_reason"]
        sel = ", ".join(cols)
        chk["order_lines_other_columns_changed_rows"] = spark.sql(
            f"(SELECT {sel} FROM {ol} VERSION AS OF '{TAG}-before' EXCEPT ALL SELECT {sel} FROM {ol}) "
            f"UNION ALL (SELECT {sel} FROM {ol} EXCEPT ALL SELECT {sel} FROM {ol} VERSION AS OF '{TAG}-before')").count()
        chk["old_version_columns"] = spark.sql(f"SELECT * FROM {ol} VERSION AS OF '{TAG}-before'").columns[-4:]
        b, a = ev["before"], ev["after"]
        chk["events_snapshot_unchanged"] = b["events"]["snapshot"] == a["events"]["snapshot"]
        chk["events_files_unchanged"] = b["events"]["file_paths"] == a["events"]["file_paths"]
        kept = set(b["order_lines"]["file_paths"]) & set(a["order_lines"]["file_paths"])
        chk["order_lines_files_kept"] = len(kept)
        chk["order_lines_files_rewritten"] = len(set(b["order_lines"]["file_paths"]) - kept)
        # a query across the old (month) and new (day) spec boundary still works
        chk["events_last_90_days_rows"] = spark.sql(
            f"SELECT count(*) FROM {s.t('events')} WHERE event_ts >= TIMESTAMP '2026-07-03 00:00:00'").first()[0]
        ev["checks"] = chk
        ok = (chk["corrected_without_reason"] == 0 and chk["reason_without_correction"] == 0
              and chk["order_lines_other_columns_changed_rows"] == 0 and chk["events_files_unchanged"])
        for n in names:   # keep the evidence readable
            for k in ("before", "after_alter", "after"):
                ev[k][n]["file_count"] = len(ev[k][n].pop("file_paths"))
        out = f"/home/jovyan/work/evidence/change_requests/{run.run_id}.json"
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w") as f:
            json.dump(ev, f, indent=1, default=str)
        print(json.dumps({"migrations": ev["migrations_applied"], "checks": chk}, indent=1, default=str))
        if not ok:
            raise RuntimeError("change-request checks failed; see " + out)
        run.detail.update(checks=chk, evidence=out)
        run.succeed()
    except BaseException as e:
        run.fail(e)
        raise


if __name__ == "__main__":
    main()

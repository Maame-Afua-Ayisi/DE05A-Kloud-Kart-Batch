"""Apply a Finance correction list to the curated order lines.

    spark-submit work/pipeline/commands/apply_corrections.py [--file <csv>]

1. Every row of the list is loaded into kk.finance_corrections with an
   outcome: applied | duplicate_row | conflicting_amount | no_such_order_line
   | invalid. Nothing is dropped silently; Finance gets the non-applied rows back.
2. The current order_lines snapshot is tagged  fc-<raised_on>-before.
3. Applied rows are MERGEd into kk.order_lines (one commit), tagged
   fc-<raised_on>-after. The same tags are put on promo_performance around
   its refresh, so an auditor gets "before" and "after" by time travel:
       SELECT ... FROM lake.kk.promo_performance VERSION AS OF 'fc-2026-09-18-before'
Re-running with the same file gives the same result (idempotent): the file's
rows are replaced, and the MERGE sets values rather than adding to them.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # work/pipeline
from pyspark.sql import Window  # noqa: E402
from pyspark.sql import functions as F  # noqa: E402

from kloudkart import config  # noqa: E402
from kloudkart.publish import promo, tables  # noqa: E402
from kloudkart.ingest import sources  # noqa: E402
from kloudkart.runlog import RunLog, snapshot_id  # noqa: E402


def tag(spark, table, name):
    sid = snapshot_id(spark, table)
    spark.sql(f"ALTER TABLE {table} CREATE TAG IF NOT EXISTS `{name}` AS OF VERSION {sid} RETAIN 3650 DAYS")
    return sid


def classify(spark, s, raw):
    full_key = ["order_id", "line_no", "correct_discount_ghs", "reason", "raised_on"]
    w_dup = Window.partitionBy(*full_key).orderBy(F.monotonically_increasing_id())
    w_key = Window.partitionBy("order_id", "line_no")
    lines = spark.table(s.t("order_lines")).select(
        "order_id", "line_no", F.col("discount_exported_ghs").alias("discount_before_ghs"),
        F.col("gross_ghs").alias("_gross"))
    df = (raw.withColumn("_dup", F.row_number().over(w_dup))
          .withColumn("_amounts", F.size(F.collect_set("correct_discount_ghs").over(w_key)))
          .join(lines, ["order_id", "line_no"], "left"))
    invalid = (F.col("order_id").isNull() | (F.col("order_id") == "") | F.col("line_no").isNull()
               | F.col("correct_discount_ghs").isNull() | F.col("raised_on").isNull()
               | (F.col("correct_discount_ghs") < 0)
               | (F.col("_gross").isNotNull() & (F.col("correct_discount_ghs") > F.col("_gross"))))
    outcome = (F.when(invalid, "invalid")
               .when(F.col("_amounts") > 1, "conflicting_amount")
               .when(F.col("_dup") > 1, "duplicate_row")
               .when(F.col("_gross").isNull(), "no_such_order_line")
               .otherwise("applied"))
    return df.select("order_id", "line_no", "correct_discount_ghs", "reason", "raised_on",
                     outcome.alias("outcome"), "discount_before_ghs", "raw_line_no", "raw_amount",
                     "source_file", F.current_timestamp().alias("loaded_at"))


def main():
    s = config.Settings()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default=os.path.join(s.data_root, "corrections", "finance_corrections.csv"))
    a = ap.parse_args()
    spark = config.spark_session("kk-apply-corrections")
    tables.create_all(spark, s)
    run = RunLog(spark, s, "apply_corrections", os.path.basename(a.file)).start()
    try:
        raw = sources.read_corrections_csv(spark, a.file)
        c = classify(spark, s, raw).withColumn("run_id", F.lit(run.run_id))
        # replace this list's rows, keep other lists', in one commit (table is small)
        others = spark.table(s.t("finance_corrections")).where(F.col("source_file") != a.file)
        others.unionByName(c).writeTo(s.t("finance_corrections")).overwrite(F.lit(True))
        fc = spark.table(s.t("finance_corrections")).where(F.col("source_file") == a.file)
        counts = {r.outcome: r["count"] for r in fc.groupBy("outcome").count().collect()}
        run.detail["outcomes"] = counts
        raised = [str(r[0]) for r in fc.where("outcome='applied'").select("raised_on").distinct().collect()]
        label = "fc-" + ("_".join(sorted(raised)) or "none")
        run.detail["before"] = {"order_lines": tag(spark, s.t("order_lines"), f"{label}-before")}
        promo.refresh(spark, s)   # make sure the "before" promo table reflects current lines
        run.detail["before"]["promo_performance"] = tag(spark, s.t("promo_performance"), f"{label}-before")
        src = a.file.replace("'", "''")
        spark.sql(f"""
            MERGE INTO {s.t('order_lines')} t
            USING (SELECT order_id, line_no, correct_discount_ghs, raised_on, reason FROM {s.t('finance_corrections')}
                   WHERE outcome = 'applied' AND source_file = '{src}') c
            ON t.order_id = c.order_id AND t.line_no = c.line_no
            WHEN MATCHED THEN UPDATE SET
              t.discount_ghs = c.correct_discount_ghs,
              t.net_revenue_ghs = CAST(t.gross_ghs - c.correct_discount_ghs AS decimal(14,2)),
              t.correction_raised_on = c.raised_on,
              t.correction_reason = c.reason""")
        run.detail["after"] = {"order_lines": tag(spark, s.t("order_lines"), f"{label}-after")}
        promo.refresh_daily(spark, s, None)
        promo.refresh(spark, s)
        run.detail["after"]["promo_performance"] = tag(spark, s.t("promo_performance"), f"{label}-after")
        rows = [(run.run_id, os.path.basename(a.file), "finance_corrections", "all", "outcome", k, int(v))
                for k, v in counts.items()]
        spark.createDataFrame(rows, spark.table(s.t("reconciliation")).schema).writeTo(
            s.t("reconciliation")).append()
        print("[corrections]", counts, "tags:", label)
        fc.where("outcome != 'applied'").orderBy("outcome", "order_id").show(50, truncate=False)
        for n in ("order_lines", "daily_category_metrics", "promo_performance"):
            spark.sql(f"ALTER TABLE {s.t(n)} CREATE OR REPLACE TAG `last-good` RETAIN 90 DAYS")
        run.succeed()
    except BaseException as e:
        run.fail(e)
        raise


if __name__ == "__main__":
    main()

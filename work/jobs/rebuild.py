"""Rebuild the curated history from the raw exports.

    spark-submit work/jobs/rebuild.py --full
    spark-submit work/jobs/rebuild.py --month 2025-11      # one month, nothing else touched

Environment: KK_DATA_ROOT (raw exports), KK_NAMESPACE (catalog namespace),
KK_LATE_DAYS. Each table is replaced in ONE Iceberg commit (atomic: a reader
sees the old month or the new month, never half). Run status: kk.pipeline_runs.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyspark.sql import Observation  # noqa: E402
from pyspark.sql import functions as F  # noqa: E402

from kk import config, contracts, curate, promo, sources, tables  # noqa: E402
from kk.runlog import RunLog  # noqa: E402


class ReconciliationError(RuntimeError):
    pass


def month_cond(col: str, month: str | None):
    if month is None:
        return F.lit(True)
    lo, hi = sources._month_bounds(month)
    return (F.col(col) >= F.lit(f"{lo} 00:00:00").cast("timestamp")) & (
        F.col(col) < F.lit(f"{hi} 00:00:00").cast("timestamp"))


def last_commit(spark, table):
    r = spark.sql(f"SELECT snapshot_id, summary FROM {table}.snapshots ORDER BY committed_at DESC LIMIT 1").first()
    return r.snapshot_id, {k: int(v) for k, v in r.summary.items() if k.endswith("records") and v.isdigit()}


def mark_last_good(spark, s, names):
    """Move the `last-good` tag to the state this reconciled run just published
    (runbooks/recovery.md §4). The previous last-good stays reachable by id."""
    for n in names:
        spark.sql(f"ALTER TABLE {s.t(n)} CREATE OR REPLACE TAG `last-good` RETAIN 90 DAYS")


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--full", action="store_true")
    g.add_argument("--month", help="YYYY-MM")
    ap.add_argument("--skip-summaries", action="store_true",
                    help="do not refresh promo_performance / daily metrics (timing experiments)")
    a = ap.parse_args()
    if a.month and not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", a.month):
        ap.error("--month must be YYYY-MM")
    s = config.Settings()
    month = a.month
    scope = month or "full"
    spark = config.spark_session(f"kk-rebuild-{scope}")
    tables.create_all(spark, s)
    run = RunLog(spark, s, "rebuild", scope).start()
    recon = []

    def rec(source, stage, reason, n):
        recon.append((run.run_id, scope, source, month or "all", stage, reason, int(n or 0)))

    try:
        root = s.data_root
        run.detail["data_root"] = root
        # ------------------------------------------- checks first, writes after
        # Every schema contract (raised while listing the files) and both
        # preflights run before the first write, so a stop here really has
        # written nothing (drill B, 2026-12-13: reference tables used to be
        # rewritten before the events contract was checked).
        products_src = sources.read_products(spark, root)
        promotions_src = sources.read_promotions(spark, root)
        raw_e, fam_e = sources.read_events(spark, root, month, s.late_days)
        raw_o, fam_o = sources.read_order_lines(spark, root, month)
        run.detail["events_preflight"] = curate.preflight_events(raw_e, products_src, s.late_days)
        run.detail["orders_preflight"] = curate.preflight_orders(raw_o, products_src)

        # reference data: small, replaced whole every run
        products_src.writeTo(s.t("products")).overwrite(F.lit(True))
        promotions_src.writeTo(s.t("promotions")).overwrite(F.lit(True))
        products = spark.table(s.t("products"))

        # ---------------------------------------------------------- events
        obs_e = Observation("events")
        curate.curate_events(raw_e, products, obs_e).writeTo(s.t("events")).overwrite(month_cond("event_ts", month))
        snap_e, sum_e = last_commit(spark, s.t("events"))
        m_e = obs_e.get
        run.detail["events"] = {"snapshot": snap_e, **m_e, **sum_e}
        if month is None:
            footer = contracts.footer_rows(fam_e["click_legacy"] + fam_e["click_platform"])
            rec("clickstream", "raw", "rows in export files (footers)", footer)
            if footer != m_e["rows_in"]:
                raise ReconciliationError(f"events: footers say {footer} rows, Spark read {m_e['rows_in']}")
        rec("clickstream", "raw", "rows read in scope", m_e["rows_in"])
        rec("clickstream", "raw", "of which legacy storefront", m_e["legacy_rows_in"])
        rec("clickstream", "removed", "duplicate event_id (platform re-send)", m_e["duplicates_removed"])
        rec("clickstream", "curated", "rows written to kk.events", sum_e.get("added-records"))
        if m_e["rows_in"] - m_e["duplicates_removed"] != sum_e.get("added-records", 0):
            raise ReconciliationError(f"events do not balance: {m_e} vs {sum_e}")

        # ------------------------------------------------------ order lines
        obs_o = Observation("orders")
        corr = spark.table(s.t("finance_corrections"))
        ev_t = spark.table(s.t("events"))
        if month:   # purchases for orders recorded up to a day either side of the month
            lo, hi = sources._month_bounds(month)
            ev_t = ev_t.where((F.col("event_ts") >= F.lit(f"{lo} 00:00:00").cast("timestamp") - F.expr("INTERVAL 1 DAY"))
                              & (F.col("event_ts") < F.lit(f"{hi} 00:00:00").cast("timestamp") + F.expr("INTERVAL 1 DAY")))
            raw_o = raw_o.where(
                (F.col("order_ts_recorded") >= F.lit(f"{lo} 00:00:00").cast("timestamp") - F.expr("INTERVAL 2 HOURS"))
                & (F.col("order_ts_recorded") < F.lit(f"{hi} 00:00:00").cast("timestamp") + F.expr("INTERVAL 2 HOURS")))
        curate.curate_order_lines(raw_o, products, corr, curate.purchase_times(ev_t), obs_o,
                                  None if month is None else month_cond("order_ts", month)
                                  ).writeTo(s.t("order_lines")).overwrite(month_cond("order_ts", month))
        snap_o, sum_o = last_commit(spark, s.t("order_lines"))
        m_o = obs_o.get
        run.detail["order_lines"] = {"snapshot": snap_o, **m_o, **sum_o}
        if month is None:
            footer = contracts.footer_rows(fam_o["orders_legacy"] + fam_o["orders_platform"])
            rec("orders", "raw", "rows in export files (footers)", footer)
            if footer != m_o["rows_in"]:
                raise ReconciliationError(f"orders: footers say {footer} rows, Spark read {m_o['rows_in']}")
        rec("orders", "raw", "rows read in scope", m_o["rows_in"])
        rec("orders", "removed", "older export of a line re-exported later", m_o["superseded_removed"])
        rec("orders", "curated", "rows written to kk.order_lines", sum_o.get("added-records"))
        rec("orders", "changed", "order time moved back 1h (gateway lag), kept", m_o["gateway_shift_fixed"])
        rec("orders", "check", "order with no purchase event (time kept as recorded)", m_o["no_purchase_event"])
        rec("orders", "check", "order/purchase gap > 5 min not explained by the gateway", m_o["unexplained_lag"])
        if m_o["unexplained_lag"]:
            raise ReconciliationError(f"{m_o['unexplained_lag']} order lines have an unexplained time gap "
                                      "to their purchase event: a new timing problem; investigate before publishing")
        if m_o["rows_in"] - m_o["superseded_removed"] != sum_o.get("added-records", 0):
            raise ReconciliationError(f"order lines do not balance: {m_o} vs {sum_o}")
        applied = spark.table(s.t("order_lines")).where(month_cond("order_ts", month)).where(
            "correction_raised_on IS NOT NULL").count()
        rec("orders", "changed", "Finance correction applied, kept", applied)
        no_reason = spark.table(s.t("order_lines")).where(month_cond("order_ts", month)).where(
            "correction_raised_on IS NOT NULL AND correction_reason IS NULL").count()
        if no_reason:
            raise ReconciliationError(f"{no_reason} corrected lines have no correction_reason")

        spark.createDataFrame(recon, spark.table(s.t("reconciliation")).schema).writeTo(
            s.t("reconciliation")).append()
        if not a.skip_summaries:
            promo.refresh_daily(spark, s, month)
            run.detail["promo_refresh"] = promo.refresh(spark, s, month)
            print(f"[promo] {run.detail['promo_refresh']['mode']} refresh: "
                  f"{run.detail['promo_refresh'].get('refreshed', 'all')} promotions")
            run.detail["promo_performance_snapshot"] = last_commit(spark, s.t("promo_performance"))[0]
        for r in recon:
            print(f"[recon] {r[2]:<12} {r[4]:<8} {r[5]:<45} {r[6]:>14,}")
        mark_last_good(spark, s, ["events", "order_lines"] +
                       ([] if a.skip_summaries else ["daily_category_metrics", "promo_performance"]))
        run.succeed()
    except BaseException as e:
        run.fail(e)
        raise


if __name__ == "__main__":
    main()

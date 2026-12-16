"""Promotion performance: each promotion's window against the same clock
window on comparable ordinary days. Method: docs/decisions/0005 and data_findings.

Comparable days = the nearest same-weekday days, two before and two after the
promotion (looking up to 8 weeks out), skipping any day touched by a
promotion and any day the storefront was dark. Same weekday removes the
weekly cycle; nearest days keep seasonal drift small; both sides cancel the
growth trend. The spread across those days (min/max) is published with the
average, so a lift smaller than ordinary variation is visible as such.
"""
from __future__ import annotations

import datetime as dt

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from ..config import Settings

PER_SIDE = 2
MAX_WEEKS = 8


def _days_touched(start: dt.datetime, end: dt.datetime) -> set[dt.date]:
    d, out = start.date(), set()
    while dt.datetime.combine(d, dt.time()) < end:
        out.add(d)
        d += dt.timedelta(days=1)
    return out


def comparison_days(promos, active_days: set[dt.date]) -> dict[str, list[dt.date]]:
    """promos: rows with promo_code, starts_at, ends_at. active_days: days the
    storefront traded (dark days excluded by absence)."""
    promo_days = set()
    for p in promos:
        promo_days |= _days_touched(p.starts_at, p.ends_at)
    out = {}
    for p in promos:
        d0 = p.starts_at.date()
        before, after = [], []
        for k in range(1, MAX_WEEKS + 1):
            for side, sign in ((before, -1), (after, 1)):
                d = d0 + dt.timedelta(weeks=sign * k)
                if len(side) < PER_SIDE and d in active_days and d not in promo_days:
                    side.append(d)
        out[p.promo_code] = sorted(before + after)
    return out


def window_days(promos, comp: dict) -> dict[str, set[dt.date]]:
    """Every day a promotion's row reads: its own window and its comparison-day windows."""
    out = {}
    for p in promos:
        length = p.ends_at - p.starts_at
        offset = p.starts_at - dt.datetime.combine(p.starts_at.date(), dt.time())
        days = _days_touched(p.starts_at, p.ends_at)
        for d in comp[p.promo_code]:
            st = dt.datetime.combine(d, dt.time()) + offset
            days |= _days_touched(st, st + length)
        out[p.promo_code] = days
    return out


def affected_promos(promos, comp: dict, stored_comp: dict, lo: dt.date, hi: dt.date) -> dict[str, str]:
    """Promotions whose row can change when only the days [lo, hi) changed:
    a window day falls in that range, or the comparison days moved (the
    range's daily counts feed the choice), or the promotion has no stored row.
    Returns {promo_code: reason}."""
    out = {}
    for code, days in window_days(promos, comp).items():
        if code not in stored_comp:
            out[code] = "no stored row"
        elif sorted(stored_comp[code] or []) != comp[code]:
            out[code] = "comparison days changed"
        elif any(lo <= d < hi for d in days):
            out[code] = "a window day is in the reprocessed month"
    return out


def _day_ranges(days) -> list[tuple[dt.date, dt.date]]:
    """Sorted days collapsed into [start, end) ranges of consecutive days."""
    out = []
    for d in sorted(days):
        if out and out[-1][1] == d:
            out[-1] = (out[-1][0], d + dt.timedelta(days=1))
        else:
            out.append((d, d + dt.timedelta(days=1)))
    return out


def _in_days(col: str, days):
    """A plain range predicate on the timestamp, so Iceberg can skip files by partition and column stats."""
    cond = F.lit(False)
    for a, b in _day_ranges(days):
        cond = cond | ((F.col(col) >= F.lit(f"{a} 00:00:00").cast("timestamp"))
                       & (F.col(col) < F.lit(f"{b} 00:00:00").cast("timestamp")))
    return cond


def trading_days(spark: SparkSession, s: Settings) -> set[dt.date]:
    """Days the storefront traded normally. The cut-over days 2025-07-12/13
    are not empty (258 and 87 events from sessions spanning midnight), so
    'has events' is the wrong test: a day counts if it has at least 20% of
    the median day's events (data_findings D5)."""
    daily = (spark.table(s.t("daily_category_metrics")).groupBy("day")
             .agg(F.sum("events").alias("n")).collect())
    ns = sorted(r.n for r in daily)
    med = ns[len(ns) // 2] if ns else 0
    return {r.day for r in daily if r.n >= 0.2 * med}


def _windows(spark: SparkSession, promos, comp: dict) -> DataFrame:
    rows = []
    for p in promos:
        length = p.ends_at - p.starts_at
        offset = p.starts_at - dt.datetime.combine(p.starts_at.date(), dt.time())
        rows.append((p.promo_code, "promo", p.starts_at.date(), p.starts_at, p.ends_at, p.category))
        for d in comp[p.promo_code]:
            s = dt.datetime.combine(d, dt.time()) + offset
            rows.append((p.promo_code, "baseline", d, s, s + length, p.category))
    return spark.createDataFrame(
        rows, "promo_code string, role string, day date, win_start timestamp, win_end timestamp, category string")


def build(spark: SparkSession, s: Settings, only: set[str] | None = None,
          promos=None, comp: dict | None = None) -> DataFrame:
    """The promotion table; with `only`, just those promotions' rows, reading
    only the days their windows touch. Comparison days are always chosen
    against ALL promotions (a promotion day is never a comparison day)."""
    if promos is None:
        promos = spark.table(s.t("promotions")).orderBy("starts_at").collect()
    if comp is None:
        comp = comparison_days(promos, trading_days(spark, s))
    ev_all = spark.table(s.t("events"))
    ol_all = spark.table(s.t("order_lines"))
    p = spark.table(s.t("promotions"))
    if only is not None:
        promos = [x for x in promos if x.promo_code in only]
        days = set().union(*window_days(promos, comp).values()) if promos else set()
        ev_all = ev_all.where(_in_days("event_ts", days))
        ol_all = ol_all.where(_in_days("order_ts", days))
        p = p.where(F.col("promo_code").isin(sorted(only)))
    win = F.broadcast(_windows(spark, promos, comp))
    # a window never spans midnight except Black Friday's, which is exactly one
    # day, so (day = date of the instant) is an equi-join key for the range join
    in_cat = (F.col("w.category") == "ALL") | (F.col("e.category") == F.col("w.category"))

    ev = ev_all.alias("e")
    e = (ev.join(win.alias("w"), F.to_date("e.event_ts") == F.col("w.day"))
         .where((F.col("e.event_ts") >= F.col("w.win_start")) & (F.col("e.event_ts") < F.col("w.win_end")) & in_cat)
         .groupBy("w.promo_code", "w.role", "w.day").agg(
             F.sum((F.col("e.event_type") == "view").cast("long")).alias("views"),
             F.sum((F.col("e.event_type") == "cart_add").cast("long")).alias("cart_adds"),
             F.sum((F.col("e.event_type") == "purchase").cast("long")).alias("purchases"),
             F.countDistinct("e.session_id").alias("sessions")))

    ol = ol_all.where("counts_as_sale").alias("e")
    ow = (ol.join(win.alias("w"), F.to_date("e.order_ts") == F.col("w.day"))
          .where((F.col("e.order_ts") >= F.col("w.win_start")) & (F.col("e.order_ts") < F.col("w.win_end"))))
    sale = ~F.col("e.is_free_gift")
    o = ow.groupBy("w.promo_code", "w.role", "w.day").agg(
        F.countDistinct(F.when(in_cat & sale, F.col("e.order_id"))).alias("orders"),
        F.sum(F.when(in_cat & sale, F.col("e.quantity")).otherwise(0)).alias("units"),
        F.sum(F.when(in_cat & sale, F.col("e.gross_ghs")).otherwise(0)).alias("gross_ghs"),
        F.sum(F.when(in_cat & sale, F.col("e.discount_ghs")).otherwise(0)).alias("discount_ghs"),
        F.sum(F.when(in_cat & sale, F.col("e.net_revenue_ghs")).otherwise(0)).alias("net_revenue_ghs"),
        F.sum(F.when(in_cat & sale & F.col("e.is_bulk_buyer"), F.col("e.net_revenue_ghs")).otherwise(0))
        .alias("bulk_buyer_net_ghs"),
        F.sum(F.when(F.col("e.is_free_gift"), 1).otherwise(0)).alias("free_gift_lines"),
        F.sum(F.col("e.net_revenue_ghs")).alias("store_net_revenue_ghs"))
    gifts = (ow.where("e.is_free_gift").join(spark.table(s.t("products")).alias("p"), "product_id")
             .groupBy("w.promo_code", "w.role", "w.day")
             .agg(F.sum(F.col("p.list_price_ghs") * F.col("e.quantity")).alias("free_gift_value_ghs")))
    dayrev = (ol_all.where("counts_as_sale")
              .groupBy(F.to_date("order_ts").alias("day")).agg(F.sum("net_revenue_ghs").alias("day_net_revenue_ghs")))

    keys = _windows(spark, promos, comp).select("promo_code", "role", "day")
    per_day = (keys.join(e, ["promo_code", "role", "day"], "left").join(o, ["promo_code", "role", "day"], "left")
               .join(gifts, ["promo_code", "role", "day"], "left").join(dayrev, "day", "left")
               .na.fill(0))
    metrics = ["views", "cart_adds", "purchases", "sessions", "orders", "units", "gross_ghs", "discount_ghs",
               "net_revenue_ghs", "bulk_buyer_net_ghs", "free_gift_lines", "free_gift_value_ghs",
               "store_net_revenue_ghs", "day_net_revenue_ghs"]
    promo = per_day.where("role = 'promo'").select("promo_code", *metrics)
    base = per_day.where("role = 'baseline'").groupBy("promo_code").agg(
        F.sort_array(F.collect_list("day")).alias("comparison_days"),
        *[F.avg(m).alias(f"base_{m}") for m in metrics],
        F.min("net_revenue_ghs").alias("base_net_revenue_min_ghs"),
        F.max("net_revenue_ghs").alias("base_net_revenue_max_ghs"))
    r = p.join(promo, "promo_code", "left").join(base, "promo_code", "left")

    def lift(a, b):
        return F.when(F.col(b) > 0, F.round(F.col(a) / F.col(b) - 1, 4))
    money = "decimal(14,2)"
    out = r.select(
        "promo_code", "promo_name", "category", "discount_pct", "starts_at", "ends_at", "comparison_days",
        "views", "cart_adds", "purchases", "sessions", "orders", "units",
        *[F.col(c).cast(money).alias(c) for c in ("gross_ghs", "discount_ghs", "net_revenue_ghs",
                                                   "bulk_buyer_net_ghs", "free_gift_value_ghs")],
        "free_gift_lines",
        F.round("base_views", 1).alias("base_views"), F.round("base_cart_adds", 1).alias("base_cart_adds"),
        F.round("base_purchases", 1).alias("base_purchases"), F.round("base_orders", 1).alias("base_orders"),
        *[F.col(c).cast(money).alias(c) for c in ("base_gross_ghs", "base_discount_ghs", "base_net_revenue_ghs",
                                                   "base_net_revenue_min_ghs", "base_net_revenue_max_ghs")],
        lift("views", "base_views").alias("views_lift"),
        lift("orders", "base_orders").alias("orders_lift"),
        lift("net_revenue_ghs", "base_net_revenue_ghs").alias("net_revenue_lift"),
        (F.col("net_revenue_ghs") - F.col("base_net_revenue_ghs")).cast(money).alias("incremental_net_revenue_ghs"),
        (F.col("gross_ghs") - F.col("base_gross_ghs")).cast(money).alias("incremental_gross_ghs"),
        F.round(F.col("purchases") / F.col("views"), 4).alias("view_to_purchase"),
        F.round(F.col("base_purchases") / F.col("base_views"), 4).alias("base_view_to_purchase"),
        F.col("store_net_revenue_ghs").cast(money).alias("store_net_revenue_ghs"),
        F.col("base_store_net_revenue_ghs").cast(money).alias("base_store_net_revenue_ghs"),
        F.col("day_net_revenue_ghs").cast(money).alias("day_net_revenue_ghs"),
        F.col("base_day_net_revenue_ghs").cast(money).alias("base_day_net_revenue_ghs"),
        (F.col("day_net_revenue_ghs") - F.col("base_day_net_revenue_ghs")).cast(money)
        .alias("day_incremental_net_revenue_ghs"),
        ((F.col("net_revenue_ghs") - F.col("base_net_revenue_ghs") - F.col("free_gift_value_ghs")) > 0)
        .alias("pays_for_itself"),
        (F.col("net_revenue_ghs") > F.col("base_net_revenue_max_ghs")).alias("beats_every_comparison_day"),
        F.current_timestamp().alias("computed_at"))
    return out


PROMO_DDL = """CREATE TABLE IF NOT EXISTS {t} (
  promo_code string, promo_name string, category string, discount_pct int, starts_at timestamp,
  ends_at timestamp, comparison_days array<date>, views bigint, cart_adds bigint, purchases bigint,
  sessions bigint, orders bigint, units bigint, gross_ghs decimal(14,2), discount_ghs decimal(14,2),
  net_revenue_ghs decimal(14,2), bulk_buyer_net_ghs decimal(14,2), free_gift_value_ghs decimal(14,2),
  free_gift_lines bigint, base_views double, base_cart_adds double, base_purchases double, base_orders double,
  base_gross_ghs decimal(14,2), base_discount_ghs decimal(14,2), base_net_revenue_ghs decimal(14,2),
  base_net_revenue_min_ghs decimal(14,2), base_net_revenue_max_ghs decimal(14,2), views_lift double,
  orders_lift double, net_revenue_lift double, incremental_net_revenue_ghs decimal(14,2),
  incremental_gross_ghs decimal(14,2), view_to_purchase double, base_view_to_purchase double,
  store_net_revenue_ghs decimal(14,2), base_store_net_revenue_ghs decimal(14,2),
  day_net_revenue_ghs decimal(14,2), base_day_net_revenue_ghs decimal(14,2),
  day_incremental_net_revenue_ghs decimal(14,2), pays_for_itself boolean,
  beats_every_comparison_day boolean, computed_at timestamp)
USING iceberg TBLPROPERTIES ('format-version'='2')"""


FINGERPRINT = "kk.reference-fingerprint"


def reference_fingerprint(spark: SparkSession, s: Settings) -> str:
    """Order-independent content hash of the two reference tables the promotion
    rows depend on (names, windows, categories; gift list prices)."""
    parts = []
    for name in ("promotions", "products"):
        df = spark.table(s.t(name))
        r = df.agg(F.count(F.lit(1)).alias("n"), F.bit_xor(F.xxhash64(*df.columns)).alias("h")).first()
        parts.append(f"{name}:{r.n}:{r.h}")
    return ";".join(parts)


INPUTS = "kk.input-snapshots"


def _main_and_parent(spark: SparkSession, t: str) -> tuple[str, str]:
    r = spark.sql(f"SELECT r.snapshot_id id, s.parent_id parent FROM {t}.refs r JOIN {t}.snapshots s "
                  "ON s.snapshot_id = r.snapshot_id WHERE r.name = 'main'").first()
    return (str(r.id), str(r.parent)) if r else ("none", "none")


def _prop(spark: SparkSession, t: str, key: str) -> str | None:
    r = spark.sql(f"SHOW TBLPROPERTIES {t}").where(F.col("key") == key).first()
    return r.value if r else None


def refresh(spark: SparkSession, s: Settings, month: str | None = None) -> dict:
    """Full refresh, or, for a month reprocess, only the promotions that month
    can change (docs/decisions/0005, runtime_report §6.3). Falls back to a full
    refresh when the table is new or the reference data changed."""
    t = s.t("promo_performance")
    spark.sql(PROMO_DDL.format(t=t))
    fp = reference_fingerprint(spark, s)
    heads = {n: _main_and_parent(spark, s.t(n)) for n in ("events", "order_lines")}
    inputs = ";".join(f"{n}:{heads[n][0]}" for n in heads)
    stored_inputs = dict(x.split(":") for x in (_prop(spark, t, INPUTS) or "").split(";") if ":" in x)
    # safe only if each fact table has at most this run's one commit since the table was last computed
    one_step = all(stored_inputs.get(n) in heads[n] for n in heads)
    stored = {r.promo_code: r.comparison_days for r in spark.table(t).select("promo_code", "comparison_days").collect()}
    reason = ("full scope" if month is None else "table empty" if not stored
              else "reference data changed" if _prop(spark, t, FINGERPRINT) != fp
              else "fact tables changed outside this run" if not one_step else None)
    if reason:
        build(spark, s).writeTo(t).overwrite(F.lit(True))
        info = {"mode": "full", "reason": reason}
    else:
        promos = spark.table(s.t("promotions")).orderBy("starts_at").collect()
        comp = comparison_days(promos, trading_days(spark, s))
        y, m = map(int, month.split("-"))
        lo, hi = dt.date(y, m, 1), dt.date(y + (m == 12), m % 12 + 1, 1)
        hit = affected_promos(promos, comp, stored, lo, hi)
        if hit:
            # row-level replace in one commit (overwrite-by-filter can only drop whole files, and all rows share one)
            # at most one row per promotion: materialise it (MERGE from a view over Iceberg tables hits a Spark
            # planner error, "No plan for TableReference")
            new = build(spark, s, set(hit), promos, comp)
            spark.createDataFrame(new.collect(), new.schema).createOrReplaceTempView("kk_promo_refreshed")
            spark.sql(f"MERGE INTO {t} t USING kk_promo_refreshed n ON t.promo_code = n.promo_code "
                      "WHEN MATCHED THEN UPDATE SET * WHEN NOT MATCHED THEN INSERT *")
        info = {"mode": "partial", "promotions": len(promos), "refreshed": len(hit), "affected": hit}
    spark.sql(f"ALTER TABLE {t} SET TBLPROPERTIES ('{FINGERPRINT}'='{fp}', '{INPUTS}'='{inputs}')")
    return info


# ---------------------------------------------------------- daily summary
DAILY_DDL = """CREATE TABLE IF NOT EXISTS {t} (
  day date, category string COMMENT 'null = events with no product (searches)',
  events bigint, views bigint, searches bigint, cart_adds bigint, wishlists bigint, purchases bigint,
  sessions bigint, orders bigint, units bigint, gross_ghs decimal(16,2), discount_ghs decimal(16,2),
  net_revenue_ghs decimal(16,2), free_gift_lines bigint, promo_active boolean)
USING iceberg PARTITIONED BY (months(day)) TBLPROPERTIES ('format-version'='2')"""


def refresh_daily(spark: SparkSession, s: Settings, month: str | None):
    """Day x category summary of the curated tables (the improvement: Adwoa's
    last-90-days questions answered from ~4k rows instead of 100M)."""
    spark.sql(DAILY_DDL.format(t=s.t("daily_category_metrics")))
    ev, ol = spark.table(s.t("events")), spark.table(s.t("order_lines"))
    cond = F.lit(True)
    if month:
        y, m = map(int, month.split("-"))
        lo = dt.date(y, m, 1)
        hi = dt.date(y + (m == 12), m % 12 + 1, 1)
        ev = ev.where((F.col("event_ts") >= F.lit(str(lo)).cast("timestamp")) & (F.col("event_ts") < F.lit(str(hi)).cast("timestamp")))
        ol = ol.where((F.col("order_ts") >= F.lit(str(lo)).cast("timestamp")) & (F.col("order_ts") < F.lit(str(hi)).cast("timestamp")))
        cond = (F.col("day") >= F.lit(lo)) & (F.col("day") < F.lit(hi))
    e = ev.groupBy(F.to_date("event_ts").alias("day"), "category").agg(
        F.count(F.lit(1)).alias("events"),
        *[F.sum((F.col("event_type") == t).cast("long")).alias(n) for t, n in (
            ("view", "views"), ("search", "searches"), ("cart_add", "cart_adds"),
            ("wishlist", "wishlists"), ("purchase", "purchases"))],
        F.countDistinct("session_id").alias("sessions"))
    sale = F.col("counts_as_sale") & ~F.col("is_free_gift")
    o = ol.groupBy(F.to_date("order_ts").alias("day"), "category").agg(
        F.countDistinct(F.when(sale, F.col("order_id"))).alias("orders"),
        F.sum(F.when(sale, F.col("quantity"))).alias("units"),
        F.sum(F.when(sale, F.col("gross_ghs"))).cast("decimal(16,2)").alias("gross_ghs"),
        F.sum(F.when(sale, F.col("discount_ghs"))).cast("decimal(16,2)").alias("discount_ghs"),
        F.sum(F.when(F.col("counts_as_sale"), F.col("net_revenue_ghs"))).cast("decimal(16,2)").alias("net_revenue_ghs"),
        F.sum(F.col("is_free_gift").cast("long")).alias("free_gift_lines"))
    promo_days = set()
    for p in spark.table(s.t("promotions")).collect():
        promo_days |= _days_touched(p.starts_at, p.ends_at)
    pd_df = spark.createDataFrame([(d,) for d in sorted(promo_days)], "day date").withColumn("promo_active", F.lit(True))
    out = (e.join(o, ["day", "category"], "full").join(F.broadcast(pd_df), "day", "left")
           .na.fill(0, ["events", "views", "searches", "cart_adds", "wishlists", "purchases", "sessions",
                        "orders", "units", "free_gift_lines"])
           .na.fill(False, ["promo_active"])
           .select("day", "category", "events", "views", "searches", "cart_adds", "wishlists", "purchases",
                   "sessions", "orders", "units", "gross_ghs", "discount_ghs", "net_revenue_ghs",
                   "free_gift_lines", "promo_active"))
    out.writeTo(s.t("daily_category_metrics")).overwrite(cond)

"""Raw (already in curated vocabulary) -> curated rows. Built-ins only.

Every row that does not reach a curated table is counted with its reason, so
the reconciliation can prove raw = curated + removed-with-reason.
"""
from __future__ import annotations

import calendar
import datetime as dt
import re

from pyspark.sql import DataFrame, Observation, Window
from pyspark.sql import functions as F

from ..ingest.sources import EVENT_TYPES

# customer 100001 buys 20-200 units per line every week for two years: a
# reseller account, not an input error (data_findings F-11). Kept and flagged.
BULK_BUYER_IDS = [100001]
NOT_A_SALE = ["cancelled", "returned"]
KNOWN_STATUSES = ["delivered", "pending", "cancelled", "returned"]
KNOWN_CHANNELS = ["web", "app", "whatsapp"]
# A purchase event is logged 5-60 s before its order (p01-p99, every channel
# and month). App orders from 2025-03-01 to 2026-04-30 were stamped one hour
# late by the payment gateway: order minus purchase = 3,605-3,658 s
# (data_findings F-03). An order is moved back exactly one hour only when its
# own purchase event shows that lag; nothing is inferred from dates.
GATEWAY_LAG_S = 3600
GATEWAY_TOLERANCE_S = 600


class PreflightFailure(RuntimeError):
    """The raw data parsed, but its values break an expectation that, if
    ignored, would silently change Nana's numbers. The run stops."""


# ------------------------------------------------------- audit (write-audit-publish)
# The rebuild writes each table to an audit branch, checks what it wrote, and
# only then publishes the branch to `main` (rebuild.py). The value checks below
# run inside the write itself (Observations) or as a small query on the branch,
# so no separate pass over the raw data is needed. The preflight_* functions
# further down are the original pre-write checks over the raw rows: they now
# run only to explain a failed write, and in the unit tests.
EVENT_FOLDER = r"(clickstream/[^/]+(?:/month=\d+)?)/"
ORDER_FOLDER = r"(orders/export_date=[^/]+)/"
EVENT_PRICE_RATIO = (0.5, 1.05)   # mean shown / list price per arrival folder
ORDER_PRICE_RATIO = (0.9, 1.1)    # mean unit / list price per export folder


def _too_late(late_days: int):
    """An event must arrive in a folder a single-month reprocess will read:
    platform day folders up to `late_days` after its month ends, legacy month
    folders at most one month later (data_findings F-10)."""
    ing = F.regexp_extract("source_file", r"ingest_date=(\d{4}-\d{2}-\d{2})", 1)
    ym = F.regexp_extract("source_file", r"year=(\d{4})/month=(\d{2})", 0)
    return F.when(ing != "", F.datediff(F.to_date(ing), F.last_day(F.to_date("event_ts"))) > late_days) \
        .when(ym != "", F.months_between(
            F.to_date(F.concat(F.regexp_extract("source_file", r"year=(\d{4})", 1), F.lit("-"),
                               F.regexp_extract("source_file", r"month=(\d{2})", 1), F.lit("-01"))),
            F.trunc(F.to_date("event_ts"), "MM")) > 1).otherwise(F.lit(False))


def arrived_too_late(source_file: str, event_month: dt.date, late_days: int) -> bool:
    """The rule of _too_late, for one (file, event month) group: the audit
    evaluates it on a few thousand groups instead of on every row."""
    m = re.search(r"ingest_date=(\d{4})-(\d{2})-(\d{2})", source_file)
    if m:
        last = event_month.replace(day=calendar.monthrange(event_month.year, event_month.month)[1])
        return (dt.date(*map(int, m.groups())) - last).days > late_days
    m = re.search(r"year=(\d{4})/month=(\d{2})", source_file)
    if m:
        y, mo = map(int, m.groups())
        return (y - event_month.year) * 12 + (mo - event_month.month) > 1
    return False


def unknown_product_problems(stats: list, what: str) -> list[str]:
    n = sum(r.unknown_product for r in stats)
    return [f"{n} {what} for products not in the catalogue"] if n else []


def file_stats(written: DataFrame, products: DataFrame, price_col: str, month_col: str | None = None) -> list:
    """One small query on the rows just written (the audit branch): per file
    (and event month), the sum and count of price / list price and the rows
    whose product is not in the catalogue. Hash aggregation in Spark; a few
    thousand rows reach the driver."""
    ratio = F.col(price_col).cast("double") / F.col("list_price_ghs").cast("double")
    keys = [F.col("source_file")] + ([F.trunc(month_col, "MM").alias("month")] if month_col else [])
    return (written.select("source_file", "product_id", price_col, *([month_col] if month_col else []))
            .join(F.broadcast(products.select("product_id", "list_price_ghs")), "product_id", "left")
            .groupBy(*keys).agg(F.sum(ratio).alias("s"), F.count(ratio).alias("n"),
                                F.count(F.lit(1)).alias("rows"),
                                F.sum((F.col("product_id").isNotNull() & F.col("list_price_ghs").isNull())
                                      .cast("long")).alias("unknown_product")).collect())


def too_late_problems(stats: list, folder_re: str, late_days: int) -> list[str]:
    late: dict[str, int] = {}
    for r in stats:
        if arrived_too_late(r.source_file, r.month, late_days):
            m = re.search(folder_re, r.source_file)
            late[m.group(1) if m else r.source_file] = late.get(m.group(1) if m else r.source_file, 0) + r.rows
    return [f"{f}: {n} events arrived later than the {late_days}-day late window; "
            "a single-month reprocess would miss them - raise KK_LATE_DAYS" for f, n in sorted(late.items())]


def order_audit_problems(m: dict) -> list[str]:
    return [f"{m[k]} lines with {k.replace('_', ' ')}"
            for k in ("bad_customer", "bad_status", "bad_channel", "unknown_product", "bad_amount") if m[k]]


def price_ratio_problems(per_file: list, folder_re: str, band: tuple[float, float], what: str) -> list[str]:
    """Mean price / list price per arrival folder over the rows just written
    (a pesewas/cedis mix-up shows as a 100x ratio), from file_stats."""
    folders: dict[str, list[float]] = {}
    for r in per_file:
        m = re.search(folder_re, r.source_file)
        acc = folders.setdefault(m.group(1) if m else "", [0.0, 0])
        acc[0] += r.s or 0.0
        acc[1] += r.n
    lo, hi = band
    return [f"{f}: mean {what} / list price is {s / n:.3f} (expected {lo}-{hi}): price unit or meaning changed?"
            for f, (s, n) in sorted(folders.items()) if n and not (lo <= s / n <= hi)]


# ------------------------------------------------------------------ preflight
def preflight_events(raw: DataFrame, products: DataFrame, late_days: int) -> dict:
    """The original pre-write pass over the raw events: vocabulary, required
    fields, and the price unit per arrival folder. Since write-audit-publish
    it runs only to explain a failed write (rebuild.py), with per-folder detail."""
    folder = F.regexp_extract("source_file", EVENT_FOLDER, 1)
    too_late = _too_late(late_days)
    p = raw.join(F.broadcast(products.select("product_id", "list_price_ghs")), "product_id", "left")
    per_folder = (p.groupBy(folder.alias("folder")).agg(
        F.count(F.lit(1)).alias("rows"),
        F.sum(F.col("event_type").isNull().cast("long")).alias("unknown_type"),
        F.collect_set(F.when(F.col("event_type").isNull(), F.col("raw_event_type"))).alias("unknown_values"),
        F.sum((F.col("event_id").isNull() | F.col("event_ts").isNull()).cast("long")).alias("missing_key"),
        F.sum((F.col("product_id").isNotNull() & F.col("list_price_ghs").isNull()).cast("long")).alias("unknown_product"),
        F.sum(too_late.cast("long")).alias("too_late"),
        # mean, in double: a cedis/pesewas mix-up moves it 100x, discounts only a few %
        # (cheaper than percentile_approx over a decimal ratio: runtime_report T3)
        F.avg(F.col("price_ghs").cast("double") / F.col("list_price_ghs").cast("double")).alias("price_ratio_p50"))
        .collect())
    bad = []
    for r in per_folder:
        if r.unknown_type:
            bad.append(f"{r.folder}: {r.unknown_type} events with unmapped event_type {sorted(r.unknown_values)}")
        if r.missing_key:
            bad.append(f"{r.folder}: {r.missing_key} events with no event_id or event_ts")
        if r.unknown_product:
            bad.append(f"{r.folder}: {r.unknown_product} events for products not in the catalogue")
        if r.too_late:
            bad.append(f"{r.folder}: {r.too_late} events arrived later than the {late_days}-day late window; "
                       "a single-month reprocess would miss them - raise KK_LATE_DAYS")
        if r.price_ratio_p50 is not None and not (0.5 <= r.price_ratio_p50 <= 1.05):
            bad.append(f"{r.folder}: mean shown-price / list-price is {r.price_ratio_p50:.3f} "
                       "(expected 0.5-1.05): price unit or meaning changed?")
    if bad:
        raise PreflightFailure("EVENTS PREFLIGHT FAILED - nothing was published:\n  " + "\n  ".join(bad[:30]))
    return {"folders": len(per_folder), "rows": sum(r.rows for r in per_folder)}


def preflight_orders(raw: DataFrame, products: DataFrame) -> dict:
    folder = F.regexp_extract("source_file", ORDER_FOLDER, 1)
    p = raw.join(F.broadcast(products.select("product_id", "list_price_ghs")), "product_id", "left")
    per = (p.groupBy(folder.alias("folder")).agg(
        F.count(F.lit(1)).alias("rows"),
        F.sum(F.col("customer_id").isNull().cast("long")).alias("bad_customer"),
        F.sum((~F.col("status").isin(KNOWN_STATUSES) | F.col("status").isNull()).cast("long")).alias("bad_status"),
        F.sum((~F.col("channel").isin(KNOWN_CHANNELS) | F.col("channel").isNull()).cast("long")).alias("bad_channel"),
        F.sum(F.col("list_price_ghs").isNull().cast("long")).alias("unknown_product"),
        F.sum((F.col("order_id").isNull() | F.col("line_no").isNull() | F.col("order_ts_recorded").isNull())
              .cast("long")).alias("missing_key"),
        F.sum(((F.col("discount_ghs") < 0) | (F.col("discount_ghs") > F.col("quantity") * F.col("unit_price_ghs"))
               | (F.col("quantity") <= 0)).cast("long")).alias("bad_amount"),
        F.avg(F.col("unit_price_ghs").cast("double") / F.col("list_price_ghs").cast("double")).alias("price_ratio_p50"))
        .collect())
    bad = []
    for r in per:
        for k in ("bad_customer", "bad_status", "bad_channel", "unknown_product", "missing_key", "bad_amount"):
            if r[k]:
                bad.append(f"{r.folder}: {r[k]} lines with {k.replace('_', ' ')}")
        if r.price_ratio_p50 is not None and not (0.9 <= r.price_ratio_p50 <= 1.1):
            bad.append(f"{r.folder}: mean unit price / list price is {r.price_ratio_p50:.3f}")
    if bad:
        raise PreflightFailure("ORDERS PREFLIGHT FAILED - nothing was published:\n  " + "\n  ".join(bad[:30]))
    return {"folders": len(per), "rows": sum(r.rows for r in per)}


# --------------------------------------------------------------------- events
def curate_events(raw: DataFrame, products: DataFrame, obs: Observation) -> DataFrame:
    """Remove re-sent duplicates (same event_id), keeping the original
    delivery; add category. `obs` collects rows in / duplicates removed
    during the write itself, with no extra pass over the data. The value
    checks on the kept rows run on the audit branch (file_stats); unmapped
    event types and missing keys cannot be kept at all: the tables' NOT NULL
    columns reject them."""
    w = Window.partitionBy("event_id").orderBy(
        F.col("source_file").contains("-resend").asc(), F.col("source_file").asc())
    ranked = raw.withColumn("_rn", F.row_number().over(w))
    ranked = ranked.observe(obs, F.count(F.lit(1)).alias("rows_in"),
                            F.sum((F.col("source_system") == "legacy").cast("long")).alias("legacy_rows_in"),
                            F.sum((F.col("_rn") > 1).cast("long")).alias("duplicates_removed"))
    # No audit Observation here: a second metrics node over the 107M kept rows
    # cost 7-24 s per full run in the A/B (work/evidence/wap/ab); per-row string
    # work cost about 40 s. Both checks run per file on the branch instead.
    cats = F.broadcast(products.select("product_id", "category"))
    return (ranked.where("_rn = 1").join(cats, "product_id", "left")
            .select("event_id", "session_id", "customer_id", "product_id", "category", "event_type",
                    "event_ts", "price_ghs", "device", "city", "referrer", "order_id", "app_version",
                    "source_system", "source_file"))


# ---------------------------------------------------------------- order lines
def purchase_times(events: DataFrame) -> DataFrame:
    """First purchase-event time per order, from the curated events."""
    return (events.where("event_type = 'purchase' AND order_id IS NOT NULL")
            .groupBy("order_id").agg(F.min("event_ts").alias("purchase_ts")))


def curate_order_lines(raw: DataFrame, products: DataFrame, corrections: DataFrame,
                       purchases: DataFrame, obs: Observation, month_filter=None,
                       audit: Observation | None = None) -> DataFrame:
    """Correct the gateway lag, keep the latest export of every
    (order_id, line_no) (a re-export replaces the earlier copy: final
    statuses), and apply Finance corrections whose outcome is 'applied'."""
    lag = F.col("order_ts_recorded").cast("long") - F.col("purchase_ts").cast("long")
    shifted = (F.col("channel") == "app") & (F.abs(lag - GATEWAY_LAG_S) <= GATEWAY_TOLERANCE_S)
    raw = (raw.join(purchases, "order_id", "left")
           .withColumn("gateway_shift_fixed", F.coalesce(shifted, F.lit(False)))
           .withColumn("unexplained_lag", F.coalesce(~shifted & (F.abs(lag) > 300), F.lit(False)))
           .withColumn("no_purchase_event", F.col("purchase_ts").isNull())
           .withColumn("order_ts", F.when(F.col("gateway_shift_fixed"),
                                          F.col("order_ts_recorded") - F.expr(f"INTERVAL {GATEWAY_LAG_S} SECONDS"))
                       .otherwise(F.col("order_ts_recorded"))))
    if month_filter is not None:
        raw = raw.where(month_filter)
    key = Window.partitionBy("order_id", "line_no")
    w = key.orderBy(F.col("exported_at").desc(), F.col("export_date").desc(), F.col("source_file").desc())
    ranked = (raw.withColumn("_rn", F.row_number().over(w))
              .withColumn("superseded_copies", (F.count(F.lit(1)).over(key) - 1).cast("int")))
    ranked = ranked.observe(obs, F.count(F.lit(1)).alias("rows_in"),
                            F.sum((F.col("_rn") > 1).cast("long")).alias("superseded_removed"),
                            # counted on the surviving copy only, so the numbers describe curated lines
                            F.sum(((F.col("_rn") == 1) & F.col("gateway_shift_fixed")).cast("long")).alias("gateway_shift_fixed"),
                            F.sum(F.col("unexplained_lag").cast("long")).alias("unexplained_lag"),
                            F.sum(F.col("no_purchase_event").cast("long")).alias("no_purchase_event"))
    corr = (corrections.where("outcome = 'applied'")
            .select("order_id", "line_no", F.col("correct_discount_ghs").alias("_corr"),
                    F.col("raised_on").alias("correction_raised_on"),
                    F.col("reason").alias("correction_reason")))
    cats = F.broadcast(products.select("product_id", "category", "list_price_ghs"))
    df = (ranked.where("_rn = 1").join(cats, "product_id", "left")
          .join(F.broadcast(corr), ["order_id", "line_no"], "left"))
    if audit is not None:   # value checks on the kept lines (order_audit_problems)
        df = df.observe(
            audit,
            F.sum(F.col("customer_id").isNull().cast("long")).alias("bad_customer"),
            F.sum((~F.col("status").isin(KNOWN_STATUSES) | F.col("status").isNull()).cast("long")).alias("bad_status"),
            F.sum((~F.col("channel").isin(KNOWN_CHANNELS) | F.col("channel").isNull()).cast("long")).alias("bad_channel"),
            F.sum(F.col("list_price_ghs").isNull().cast("long")).alias("unknown_product"),
            F.sum(((F.col("discount_ghs") < 0) | (F.col("discount_ghs") > F.col("quantity") * F.col("unit_price_ghs"))
                   | (F.col("quantity") <= 0)).cast("long")).alias("bad_amount"))
    gross = (F.col("quantity") * F.col("unit_price_ghs")).cast("decimal(14,2)")
    disc = F.coalesce(F.col("_corr"), F.col("discount_ghs"))
    return df.select(
        "order_id", "line_no", "customer_id", "product_id", "category", "quantity", "unit_price_ghs",
        F.col("discount_ghs").alias("discount_exported_ghs"),
        disc.cast("decimal(12,2)").alias("discount_ghs"),
        gross.alias("gross_ghs"),
        (gross - disc).cast("decimal(14,2)").alias("net_revenue_ghs"),
        "promo_code",
        ((F.col("promo_code") == "FREEGIFT") & (F.col("unit_price_ghs") == 0)).alias("is_free_gift"),
        F.col("customer_id").isin(BULK_BUYER_IDS).alias("is_bulk_buyer"),
        "status", (~F.col("status").isin(NOT_A_SALE)).alias("counts_as_sale"),
        "order_ts", "order_ts_recorded", "gateway_shift_fixed", "channel", "city",
        "export_date", "exported_at", "superseded_copies", "correction_raised_on", "correction_reason",
        "source_file")

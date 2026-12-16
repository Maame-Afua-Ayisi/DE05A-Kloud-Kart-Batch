"""Profile the raw exports and write every number docs/data_findings.md quotes.

    spark-submit work/pipeline/checks/diagnose.py [--root /home/jovyan/data/history]

Read-only on the exports. Output: work/evidence/diagnosis/<dataset>.json
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # work/pipeline
from pyspark.sql import functions as F  # noqa: E402
from pyspark.sql import Window  # noqa: E402

from kloudkart import config  # noqa: E402
from kloudkart.ingest import contracts, sources  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--root", default=config.Settings().data_root)
args = ap.parse_args()
root = args.root
out = {}
t0 = time.time()
spark = config.spark_session("kk-diagnose")


def rows(df, n=200):
    return [r.asDict(recursive=True) for r in df.limit(n).collect()]


def S(x):
    return json.loads(json.dumps(x, default=str))


# ---- 1. file inventory ---------------------------------------------------------
import glob  # noqa: E402
inv = {}
for fam_dir in ("clickstream/year=*/month=*", "clickstream/ingest_date=*", "orders/export_date=*"):
    files = [f for d in glob.glob(os.path.join(root, fam_dir)) for f in glob.glob(d + "/*.parquet")]
    sizes = sorted(os.path.getsize(f) for f in files)
    inv[fam_dir] = {"folders": len(glob.glob(os.path.join(root, fam_dir))), "files": len(files),
                    "bytes": sum(sizes), "median_file_bytes": sizes[len(sizes) // 2] if sizes else 0,
                    "files_under_1MB": sum(s < 1_000_000 for s in sizes),
                    "mb_prefixed": sum(os.path.basename(f).startswith("mb-") for f in files),
                    "resend_files": [f[len(root):] for f in files if "resend" in f]}
out["inventory"] = inv
t = time.time()
allclick = contracts.parquet_files(sources.click_dirs(root, None, 7))
fam = sources.classify(allclick, ["click_legacy", "click_platform"])
out["footer_check_seconds_all_click_files"] = round(time.time() - t, 1)
out["click_files_by_contract"] = {k: len(v) for k, v in fam.items()}

# ---- 2. events -----------------------------------------------------------------
ev, _ = sources.read_events(spark, root, None, 7)
_ing = F.regexp_extract("source_file", r"ingest_date=(\d{4}-\d{2}-\d{2})", 1)
_ym = F.concat(F.regexp_extract("source_file", r"year=(\d{4})", 1), F.lit("-"),
               F.regexp_extract("source_file", r"month=(\d{2})", 1), F.lit("-01"))
ev = (ev.withColumn("arrival", F.when(_ing != "", F.to_date(_ing)).otherwise(F.to_date(_ym)))
      .withColumn("event_date", F.to_date("event_ts"))
      .withColumn("is_resend", F.col("source_file").contains("resend")))
# not cached: 100M rows x all columns spills to disk; columnar re-reads of a few columns are cheaper
out["events_raw_rows"] = ev.count()
out["events_by_system"] = S(rows(ev.groupBy("source_system").agg(
    F.count("*").alias("rows"), F.min("event_ts").alias("min_ts"), F.max("event_ts").alias("max_ts"),
    F.sum(F.col("customer_id").isNull().cast("int")).alias("anon_rows")).orderBy("source_system")))
out["event_types_raw"] = S(rows(ev.groupBy("source_system", "raw_event_type", "event_type")
                                .count().orderBy("source_system", "raw_event_type")))
# anonymous representation in raw files
out["platform_customer_zero_rows"] = spark.read.schema(sources.schemas.CLICK_PLATFORM).parquet(
    *fam["click_platform"]).where("customer_id = 0").count()
out["legacy_customer_null_rows"] = spark.read.schema(sources.schemas.CLICK_LEGACY).parquet(
    *fam["click_legacy"]).where("customer_id IS NULL").count()
out["legacy_customer_zero_rows"] = spark.read.schema(sources.schemas.CLICK_LEGACY).parquet(
    *fam["click_legacy"]).where("customer_id = 0").count()
# duplicates
_h = F.xxhash64("event_ts", "session_id", "event_type", "product_id", "price_ghs", "customer_id",
                "order_id", "device", "city", "referrer")
dup = ev.groupBy("event_id").agg(F.count("*").alias("n"),
                                 (F.min(_h) != F.max(_h)).cast("int").alias("variants"),
                                 F.sum(F.col("is_resend").cast("int")).alias("in_resend"),
                                 F.min("event_date").alias("event_date")).where("n > 1")
dup.cache()
out["dup_event_ids"] = dup.count()
out["dup_extra_rows"] = dup.agg(F.sum(F.col("n") - 1)).first()[0]
out["dup_non_identical"] = dup.where("variants > 0").count()
out["dup_by_event_date"] = S(rows(dup.groupBy("event_date").agg(F.count("*").alias("ids"),
                                                                 F.sum("in_resend").alias("rows_in_resend_file"))
                                  .orderBy("event_date")))
out["resend_file_rows"] = ev.where("is_resend").count()
# arrival delay
ev_delay = ev.withColumn("delay_days", F.datediff("arrival", "event_date"))
out["arrival_delay_platform_days"] = S(rows(ev_delay.where("source_system='platform'")
                                            .groupBy("delay_days").count().orderBy("delay_days")))
out["legacy_folder_vs_event_month"] = S(rows(ev.where("source_system='legacy'").groupBy(
    F.months_between(F.trunc("arrival", "MM"), F.trunc("event_date", "MM")).alias("months_late"))
    .count().orderBy("months_late")))
out["events_landing_in_later_month_folder"] = ev.where(
    F.trunc("arrival", "MM") > F.trunc("event_date", "MM")).count()
# window, dark days
out["events_before_2024_10_01"] = ev.where("event_date < '2024-10-01'").count()
out["events_after_2026_09_30"] = ev.where("event_date > '2026-09-30'").count()
out["events_per_day_around_cutover"] = S(rows(ev.where("event_date between '2025-07-09' and '2025-07-16'")
                                              .groupBy("event_date", "source_system").count()
                                              .orderBy("event_date", "source_system")))
# prices vs list price
prod = sources.read_products(spark, root)
pe = ev.where("product_id is not null").join(F.broadcast(prod.select("product_id", "list_price_ghs", "category")),
                                             "product_id", "left")
out["events_unknown_product"] = pe.where("list_price_ghs is null").count()
ratio = (F.col("price_ghs") / F.col("list_price_ghs"))
out["event_price_to_list_ratio"] = S(rows(pe.groupBy("source_system").agg(
    F.expr("percentile_approx(price_ghs / list_price_ghs, array(0.01,0.5,0.99))").alias("p01_p50_p99"),
    F.sum((ratio > 1.001).cast("int")).alias("above_list"),
    F.sum(F.col("price_ghs").isNull().cast("int")).alias("null_price"))))
out["raw_platform_price_pesewas_sample_vs_list"] = S(rows(
    spark.read.schema(sources.schemas.CLICK_PLATFORM).parquet(*fam["click_platform"][:3])
    .join(prod, "product_id").select("product_id", "price_pesewas", "list_price_ghs"), 3))
out["search_events"] = S(rows(ev.where("event_type='search'").agg(
    F.count("*").alias("rows"), F.sum(F.col("product_id").isNotNull().cast("int")).alias("with_product"))))
# skew: share of events on the single top product
top = (ev.where("product_id is not null").groupBy("product_id").count()
       .orderBy(F.desc("count")).limit(5))
out["top_products_by_events"] = S(rows(top.join(prod.select("product_id", "product_name", "category"),
                                                "product_id")))
out["events_with_product"] = ev.where("product_id is not null").count()
out["cities"] = S(rows(ev.groupBy("city").count().orderBy(F.desc("count"))))
# hour-of-day profile either side of the platform switch (time zone check)
out["hour_profile"] = S(rows(ev.where("event_type='purchase'").groupBy(
    "source_system", F.hour("event_ts").alias("h")).count().orderBy("source_system", "h"), 60))
out["events_per_month"] = S(rows(ev.groupBy(F.date_format("event_ts", "yyyy-MM").alias("m"))
                                 .agg(F.count("*").alias("rows"),
                                      F.countDistinct("event_date").alias("days")).orderBy("m"), 40))

# ---- 3. orders -----------------------------------------------------------------
ol, ofam = sources.read_order_lines(spark, root, None)
ol.cache()
out["order_files_by_contract"] = {k: len(v) for k, v in ofam.items()}
out["order_lines_raw_rows"] = ol.count()
out["order_lines_by_export"] = S(rows(ol.groupBy("export_date").agg(
    F.count("*").alias("lines"), F.min("order_ts_recorded").alias("min_ts"),
    F.max("order_ts_recorded").alias("max_ts"),
    F.sum((F.col("status") == "pending").cast("int")).alias("pending"),
    F.sum(F.col("customer_id").isNull().cast("int")).alias("unparsed_customer")).orderBy("export_date"), 40))
k = ol.groupBy("order_id", "line_no").agg(
    F.count("*").alias("n"), F.countDistinct("status").alias("statuses"),
    F.countDistinct("discount_ghs", "quantity", "unit_price_ghs", "product_id", "order_ts").alias("value_variants"),
    F.collect_set("export_date").alias("exports")).where("n > 1")
k.cache()
out["order_line_keys_duplicated"] = k.count()
out["order_line_dup_status_changed"] = k.where("statuses > 1").count()
out["order_line_dup_values_changed"] = k.where("value_variants > 1").count()
out["order_line_dup_exports"] = S(rows(k.groupBy(F.sort_array("exports").alias("exports")).count()))
st = (ol.join(k.select("order_id", "line_no"), ["order_id", "line_no"])
      .groupBy("export_date", "status").count().orderBy("export_date", "status"))
out["dup_lines_status_by_export"] = S(rows(st))
out["status_overall"] = S(rows(ol.groupBy("status").count()))
out["pending_by_days_before_export"] = S(rows(ol.withColumn(
    "days_before", F.datediff("export_date", F.to_date("order_ts"))).groupBy("days_before").agg(
    F.count("*").alias("lines"), F.avg((F.col("status") == "pending").cast("double")).alias("pending_share"))
    .orderBy("days_before"), 50))
out["customer_id_formats"] = S(rows(ol.groupBy(
    F.when(F.col("raw_customer_id").rlike(r"^C\d+$"), "C+digits").when(
        F.col("raw_customer_id").rlike(r"^\d+$"), "digits").otherwise("other").alias("fmt"),
    (F.col("export_date") >= "2025-08-02").alias("platform_export")).count()))
out["orders_unknown_product"] = ol.join(prod, "product_id", "left_anti").count()
out["unit_price_vs_list"] = S(rows(ol.join(prod, "product_id").groupBy(
    (F.col("unit_price_ghs") == F.col("list_price_ghs")).alias("equal")).count()))
out["free_gift_lines"] = S(rows(ol.where("promo_code = 'FREEGIFT' or unit_price_ghs = 0").groupBy(
    "promo_code", (F.col("unit_price_ghs") == 0).alias("zero_price")).agg(
    F.count("*").alias("lines"), F.sum("discount_ghs").alias("discount"))))
q = ol.groupBy("customer_id").agg(F.count("*").alias("lines"), F.avg("quantity").alias("avg_qty"),
                                  F.max("quantity").alias("max_qty"))
out["top_customers_by_quantity"] = S(rows(q.orderBy(F.desc("avg_qty")).limit(5)))
out["quantity_distribution"] = S(rows(ol.groupBy(
    F.when(F.col("quantity") <= 5, F.col("quantity").cast("string")).when(F.col("quantity") < 20, "6-19")
    .otherwise("20+").alias("qty")).count().orderBy("qty")))
out["negative_or_excess_discount"] = ol.where(
    "discount_ghs < 0 or discount_ghs > quantity * unit_price_ghs").count()
out["channels"] = S(rows(ol.groupBy("channel").count()))
# gateway: order time minus purchase-event time, per channel and month
pur = (ev.where("event_type='purchase'").groupBy("order_id")
       .agg(F.max("event_ts").alias("purchase_ts")))
og = (ol.select("order_id", "channel", "order_ts_recorded", "export_date").dropDuplicates(["order_id"])
      .join(pur, "order_id", "left"))
og = og.withColumn("delta_s", F.col("order_ts_recorded").cast("long") - F.col("purchase_ts").cast("long"))
out["orders_without_purchase_event"] = og.where("purchase_ts is null").count()
out["order_minus_purchase_seconds"] = S(rows(og.groupBy(
    "channel", F.date_format("order_ts_recorded", "yyyy-MM").alias("m")).agg(
    F.count("*").alias("orders"), F.expr("percentile_approx(delta_s, array(0.01, 0.5, 0.99))").alias("p01_p50_p99"),
    F.sum((F.col("delta_s") > 1800).cast("int")).alias("over_30min")).orderBy("channel", "m"), 120))
sh = og.where("delta_s > 1800")
out["shifted_orders_bounds"] = S(rows(sh.groupBy("channel").agg(
    F.count("*").alias("orders"), F.min("order_ts_recorded").alias("first_recorded"),
    F.max("order_ts_recorded").alias("last_recorded"))))
out["app_orders_bounds_unshifted_inside_window"] = og.where(
    "channel='app' and order_ts_recorded >= '2025-03-01 01:00:00' and order_ts_recorded < '2026-05-01 01:00:00' "
    "and delta_s <= 1800").count()
pl = ev.where("event_type='purchase'").groupBy("order_id").agg(F.count("*").alias("purchase_events"))
ln = ol.dropDuplicates(["order_id", "line_no"]).groupBy("order_id").agg(F.count("*").alias("lines"))
cmp = ln.join(pl, "order_id", "full")
out["purchase_events_vs_lines"] = S(rows(cmp.groupBy(
    F.when(F.col("lines").isNull(), "event_only").when(F.col("purchase_events").isNull(), "order_only")
    .when(F.col("lines") == F.col("purchase_events"), "equal").when(
        F.col("purchase_events") == F.col("lines") * 2, "events=2x lines").otherwise("other").alias("k")).count()))

# ---- 4. promotions and discounts ----------------------------------------------------
pr = sources.read_promotions(spark, root)
pr.cache()
out["promotions"] = S(rows(pr.orderBy("starts_at"), 200))
po = pr.alias("a").join(pr.alias("b"), (F.col("a.promo_code") < F.col("b.promo_code"))
                        & (F.col("a.starts_at") < F.col("b.ends_at")) & (F.col("b.starts_at") < F.col("a.ends_at")))
out["promotion_overlaps"] = S(rows(po.select("a.promo_code", "b.promo_code", "a.starts_at", "b.starts_at")))
disc = (ol.dropDuplicates(["order_id", "line_no"]).where("promo_code is not null and promo_code != 'FREEGIFT'")
        .groupBy("promo_code", "channel").agg(
            F.count("*").alias("lines"), F.sum((F.col("discount_ghs") == 0).cast("int")).alias("zero_discount"))
        .where("zero_discount > 0"))
out["promo_lines_with_zero_discount"] = S(rows(disc.orderBy("promo_code", "channel")))
out["promo_codes_not_in_calendar"] = S(rows(ol.select("promo_code").distinct().join(
    pr, "promo_code", "left_anti")))

# ---- 5. corrections -----------------------------------------------------------------
cpath = os.path.join(root, "corrections", "finance_corrections.csv")
cr = sources.read_corrections_csv(spark, cpath)
cr.cache()
out["corrections_rows"] = cr.count()
out["corrections_reasons"] = S(rows(cr.groupBy("reason").count()))
out["corrections_unparsable"] = cr.where("line_no is null or correct_discount_ghs is null or raised_on is null").count()
out["corrections_exact_duplicate_rows"] = cr.count() - cr.dropDuplicates(
    ["order_id", "line_no", "correct_discount_ghs", "reason", "raised_on"]).count()
out["corrections_conflicting_keys"] = cr.groupBy("order_id", "line_no").agg(
    F.countDistinct("correct_discount_ghs").alias("v")).where("v > 1").count()
lines = ol.dropDuplicates(["order_id", "line_no"]).select(
    "order_id", "line_no", "discount_ghs", "promo_code", "channel", "quantity", "unit_price_ghs", "order_ts")
cj = cr.dropDuplicates(["order_id", "line_no"]).join(lines, ["order_id", "line_no"], "left")
out["corrections_match"] = S(rows(cj.groupBy("reason", F.col("discount_ghs").isNotNull().alias("matched"))
                                  .count()))
out["corrections_unmatched"] = S(rows(cj.where("discount_ghs is null").select(
    "order_id", "line_no", "correct_discount_ghs", "reason")))
out["corrections_matched_profile"] = S(rows(cj.where("discount_ghs is not null").groupBy(
    "promo_code", "channel").agg(F.count("*").alias("rows"), F.sum("discount_ghs").alias("current_discount"),
                                 F.sum("correct_discount_ghs").alias("correct_discount"),
                                 F.sum((F.col("correct_discount_ghs") > F.col("quantity") * F.col("unit_price_ghs"))
                                       .cast("int")).alias("exceeds_line_value"),
                                 F.min("order_ts").alias("from"), F.max("order_ts").alias("to"))))
out["seconds"] = round(time.time() - t0)
name = os.path.basename(root.rstrip("/"))
os.makedirs("/home/jovyan/work/evidence/diagnosis", exist_ok=True)
with open(f"/home/jovyan/work/evidence/diagnosis/{name}.json", "w") as f:
    json.dump(out, f, indent=1, default=str)
print(json.dumps({k: v for k, v in out.items() if not isinstance(v, list)}, indent=1, default=str))

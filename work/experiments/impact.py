"""What each data problem does to the promotion numbers.

Step A replicates the analyst's script (same rules, same windows), on all
rows. Each later step fixes ONE problem, cumulatively, so the difference
between consecutive steps is that problem's effect. The last step is the
curated result and must equal kk.promo_performance.

    spark-submit work/experiments/impact.py [--root R] [--ns kk] [--out NAME]
Validate step A against the analyst's own CSV at a scale it survives.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, "/home/jovyan/work/pipeline")
from pyspark.sql import functions as F  # noqa: E402

from kloudkart import config  # noqa: E402
from kloudkart.ingest import sources  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--root", default="/home/jovyan/data/history")
ap.add_argument("--ns", default="kk")
ap.add_argument("--out", default="history")
ap.add_argument("--replica-only", action="store_true")
a = ap.parse_args()
spark = config.spark_session("kk-impact")
T = lambda n: f"lake.{a.ns}.{n}"  # noqa: E731

products = sources.read_products(spark, a.root).select("product_id", "category")
promos = sources.read_promotions(spark, a.root)
days = promos.select(F.col("promo_code").alias("win_code"), "category", "starts_at", "ends_at",
                     F.explode(F.sequence(F.to_date("starts_at"), F.to_date("ends_at"))).alias("d"))
days = F.broadcast(days.withColumnRenamed("category", "p_cat"))


def in_windows(df, ts):
    j = df.join(days, F.to_date(ts) == days.d)
    j = j.where((F.col(ts) >= F.col("starts_at")) & (F.col(ts) < F.col("ends_at")))
    return j.where((F.col("p_cat") == "ALL") | (F.col("category") == F.col("p_cat")))


def ev_metrics(df, view_col, views, carts):
    return in_windows(df, "event_ts").groupBy(F.col("win_code").alias("promo_code")).agg(
        F.count_if(F.col(view_col).isin(views)).alias("views"),
        F.count_if(F.col(view_col).isin(carts)).alias("cart_adds"),
        F.count_if(F.col(view_col) == "purchase").alias("purchases"))


def ord_metrics(df, ts, keep, disc):
    w = in_windows(df.where(keep), ts)
    return w.groupBy(F.col("win_code").alias("promo_code")).agg(
        F.countDistinct("order_id").alias("orders"),
        F.round(F.sum(F.col("quantity") * F.col("unit_price_ghs") - F.col(disc)), 2).cast("double").alias("revenue_ghs"))


# raw rows, every copy, as the analyst's script loads them
raw_e, _ = sources.read_events(spark, a.root, None, 7)
raw_e = raw_e.drop("category").join(F.broadcast(products), "product_id", "left")
raw_o, _ = sources.read_order_lines(spark, a.root, None)
raw_o = raw_o.join(F.broadcast(products), "product_id", "left")

steps = []
A_ev = ev_metrics(raw_e, "raw_event_type", ["page_view"], ["cart_add"])
A_or = ord_metrics(raw_o, "order_ts_recorded", F.col("status") != "cancelled", "discount_ghs")
steps.append(("A analyst script replica", A_ev, A_or))
if not a.replica_only:
    B_ev = ev_metrics(raw_e, "event_type", ["view"], ["cart_add"])
    steps.append(("B + both platforms' event names", B_ev, A_or))
    cur_e = spark.table(T("events"))
    C_ev = ev_metrics(cur_e, "event_type", ["view"], ["cart_add"])
    steps.append(("C + re-sent duplicate events removed", C_ev, A_or))
    ol = spark.table(T("order_lines"))
    base = F.col("status") != "cancelled"
    D_or = ord_metrics(ol, "order_ts_recorded", base, "discount_exported_ghs")
    steps.append(("D + latest export of each line only", C_ev, D_or))
    E_or = ord_metrics(ol, "order_ts", base, "discount_exported_ghs")
    steps.append(("E + app gateway one-hour lag removed", C_ev, E_or))
    F_or = ord_metrics(ol, "order_ts", F.col("counts_as_sale"), "discount_exported_ghs")
    steps.append(("F + returned orders excluded", C_ev, F_or))
    G_or = ord_metrics(ol, "order_ts", F.col("counts_as_sale"), "discount_ghs")
    steps.append(("G + Finance discount corrections", C_ev, G_or))

res, codes = {}, [r.promo_code for r in promos.select("promo_code").collect()]
for name, ev, od in steps:
    rows = {r.promo_code: r.asDict() for r in
            promos.select("promo_code").join(ev, "promo_code", "left").join(od, "promo_code", "left").collect()}
    res[name] = {c: {k: (v or 0) for k, v in rows[c].items() if k != "promo_code"} for c in codes}
    tot = {k: round(sum(res[name][c][k] for c in codes), 2) for k in ("views", "cart_adds", "purchases", "orders", "revenue_ghs")}
    print(f"{name:<42}", tot, flush=True)

if not a.replica_only:   # the last step must be what the pipeline publishes
    pp = {r.promo_code: r for r in spark.table(T("promo_performance")).collect()}
    last = res[steps[-1][0]]
    mism = [c for c in codes if (last[c]["views"], last[c]["cart_adds"], last[c]["purchases"]) !=
            (pp[c].views, pp[c].cart_adds, pp[c].purchases)
            or abs(last[c]["revenue_ghs"] - float(pp[c].net_revenue_ghs)) > 0.05]
    print("last step vs promo_performance, promos differing:", mism[:10], len(mism))
    res["_check_vs_promo_performance"] = {c: {"step_G": last[c], "published": {
        "views": pp[c].views, "cart_adds": pp[c].cart_adds, "purchases": pp[c].purchases, "orders": pp[c].orders,
        "net_revenue_ghs": float(pp[c].net_revenue_ghs)}} for c in mism}
out = f"/home/jovyan/work/evidence/impact/{a.out}.json"
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(res, open(out, "w"), indent=1, default=str)
print("wrote", out)

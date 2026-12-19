"""File-layout experiments on copies of the curated tables (namespace lab_layout).

Builds the same data in several layouts, then runs the queries the business
actually asks, recording wall time (1 cold + median of 3 warm) and what the
scan touched (files, bytes) from the Spark UI's SQL metrics.

    spark-submit work/experiments/layout.py build      # (re)create the copies
    spark-submit work/experiments/layout.py query      # run the query matrix
Output: work/evidence/layout/*.json
"""
import json
import os
import re
import statistics
import sys
import time
import urllib.request

sys.path.insert(0, "/home/jovyan/work/pipeline")
from kloudkart import config  # noqa: E402

NS = "lake.lab_layout"
SRC_E, SRC_O = "lake.kk.events", "lake.kk.order_lines"
BASE = ("'format-version'='2','write.distribution-mode'='hash',"
        "'write.target-file-size-bytes'='268435456'")
LAYOUTS = {  # name -> (source, partitioning, extra properties)
    "ev_month_zstd":  (SRC_E, "months(event_ts)", "'write.parquet.compression-codec'='zstd'"),
    "ev_month_snappy": (SRC_E, "months(event_ts)", "'write.parquet.compression-codec'='snappy'"),
    "ev_month_gzip":  (SRC_E, "months(event_ts)", "'write.parquet.compression-codec'='gzip'"),
    "ev_day_zstd":    (SRC_E, "days(event_ts)", "'write.parquet.compression-codec'='zstd'"),
    "ev_day_cat_zstd": (SRC_E, "days(event_ts), category", "'write.parquet.compression-codec'='zstd'"),
    "ev_month_small":  (SRC_E, "months(event_ts)", "'write.parquet.compression-codec'='zstd',"
                        "'write.target-file-size-bytes'='2097152','write.distribution-mode'='none'"),
    "ol_month_zstd":  (SRC_O, "months(order_ts)", "'write.parquet.compression-codec'='zstd'"),
    "ol_day_zstd":    (SRC_O, "days(order_ts)", "'write.parquet.compression-codec'='zstd'"),
}
LAST90 = "TIMESTAMP '2026-07-03 00:00:00'"
EV_QUERIES = {
    "adwoa_90d_by_day_category": f"""SELECT to_date(event_ts) d, category, count_if(event_type='view') v,
        count_if(event_type='cart_add') c, count_if(event_type='purchase') p
        FROM {{t}} WHERE event_ts >= {LAST90} GROUP BY 1, 2""",
    "adwoa_90d_one_category": f"""SELECT to_date(event_ts) d, count_if(event_type='view') v,
        count_if(event_type='purchase') p FROM {{t}}
        WHERE event_ts >= {LAST90} AND category = 'Fashion' GROUP BY 1""",
    "promo_window_2h": """SELECT category, event_type, count(*) n FROM {t}
        WHERE event_ts >= TIMESTAMP '2026-03-17 18:00:00' AND event_ts < TIMESTAMP '2026-03-17 20:00:00'
        GROUP BY 1, 2""",
    "full_history_by_month_category": """SELECT date_trunc('MONTH', event_ts) m, category, count(*) n,
        count(DISTINCT session_id) s FROM {t} GROUP BY 1, 2""",
}
OL_QUERIES = {
    "adwoa_90d_revenue_by_day_category": f"""SELECT to_date(order_ts) d, category, sum(net_revenue_ghs) net
        FROM {{t}} WHERE order_ts >= {LAST90} AND counts_as_sale GROUP BY 1, 2""",
    "full_history_revenue_by_month": """SELECT date_trunc('MONTH', order_ts) m, sum(net_revenue_ghs) net
        FROM {t} WHERE counts_as_sale GROUP BY 1""",
}
OUT = "/home/jovyan/work/evidence/layout"


def table_stats(spark, t):
    r = spark.sql(f"SELECT count(*) files, sum(file_size_in_bytes) bytes, min(file_size_in_bytes) mn, "
                  f"percentile(file_size_in_bytes, 0.5) p50, max(file_size_in_bytes) mx FROM {t}.files").first()
    return {"files": r.files, "bytes": int(r.bytes), "min": int(r.mn), "p50": int(r.p50), "max": int(r.mx)}


def build(spark, only=None):
    spark.sql(f"CREATE NAMESPACE IF NOT EXISTS {NS}")
    res = {}
    for name, (src, part, props) in LAYOUTS.items():
        if only and name not in only:
            continue
        t = f"{NS}.{name}"
        spark.sql(f"DROP TABLE IF EXISTS {t} PURGE")
        t0 = time.time()
        kv = dict(re.findall(r"'([^']+)'='([^']+)'", BASE + "," + props))   # later keys win
        props_sql = ",".join(f"'{k}'='{v}'" for k, v in kv.items())
        spark.sql(f"CREATE TABLE {t} USING iceberg PARTITIONED BY ({part}) "
                  f"TBLPROPERTIES ({props_sql}) AS SELECT * FROM {src}")
        res[name] = {"write_seconds": round(time.time() - t0, 1), **table_stats(spark, t)}
        print(name, res[name], flush=True)
        path = f"{OUT}/build.json"
        old = json.load(open(path)) if os.path.exists(path) else {}
        old[name] = res[name]
        json.dump(old, open(path, "w"), indent=1)


def scan_metrics(app_id, before_ids):
    url = f"http://localhost:4040/api/v1/applications/{app_id}/sql?details=true&length=10000"
    execs = [e for e in json.load(urllib.request.urlopen(url)) if e["id"] not in before_ids]
    m = {}
    for e in execs:
        for n in e.get("nodes", []):
            if "BatchScan" in n["nodeName"]:
                for x in n.get("metrics", []):
                    m.setdefault(x["name"], []).append(x["value"])
    return m


def query(spark, only=None, out="queries.json"):
    app = spark.sparkContext.applicationId
    res = []
    plan = [(n, q) for n in LAYOUTS if n.startswith("ev_") for q in EV_QUERIES.items()] + \
           [(n, q) for n in LAYOUTS if n.startswith("ol_") for q in OL_QUERIES.items()]
    plan = [x for x in plan if not only or x[0] in only]
    for name, (qname, sql) in plan:
        t = f"{NS}.{name}"
        times, metrics = [], None
        for i in range(4):
            ids = {e["id"] for e in json.load(urllib.request.urlopen(
                f"http://localhost:4040/api/v1/applications/{app}/sql?length=10000"))}
            t0 = time.time()
            spark.sql(sql.format(t=t)).collect()
            times.append(time.time() - t0)
            if i == 0:
                metrics = scan_metrics(app, ids)
        r = {"layout": name, "query": qname, "first_run_s": round(times[0], 2),
             "warm_median_s": round(statistics.median(times[1:]), 2),
             "warm_runs_s": [round(x, 2) for x in times[1:]], "scan": metrics}
        print(json.dumps({k: v for k, v in r.items() if k != "scan"}),
              {k: v for k, v in metrics.items() if "file" in k.lower() or "size" in k.lower()}, flush=True)
        res.append(r)
    json.dump(res, open(f"{OUT}/{out}", "w"), indent=1)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    spark = config.spark_session("kk-layout-" + sys.argv[1])
    if sys.argv[1] == "build":
        build(spark, sys.argv[2:] or None)
    elif sys.argv[1] == "compact":      # the maintenance job's binpack, on a copy
        t = f"{NS}.{sys.argv[2]}"
        before = table_stats(spark, t)
        t0 = time.time()
        r = spark.sql(f"CALL lake.system.rewrite_data_files(table => '{t}', strategy => 'binpack', "
                      "options => map('min-input-files','2'))").first().asDict()
        res = {"table": t, "seconds": round(time.time() - t0, 1), "result": r,
               "before": before, "after": table_stats(spark, t)}
        print(res)
        json.dump(res, open(f"{OUT}/compact_{sys.argv[2]}.json", "w"), indent=1, default=str)
    else:
        query(spark, sys.argv[2:] or None, "queries.json" if len(sys.argv) == 2 else
              "queries_" + "_".join(sys.argv[2:]) + ".json")

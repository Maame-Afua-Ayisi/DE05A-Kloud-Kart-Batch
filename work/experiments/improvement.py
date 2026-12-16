"""Improvement measurement: Adwoa's "last 90 days by day and category" answered from
the curated events vs from the daily_category_metrics summary table.

    spark-submit work/experiments/improvement.py
Each query: 1 discarded warm-up, then 3 timed runs (median), plus bytes/files read
from the 4040 SQL REST API. Results are compared row by row.
"""
import json
import statistics
import sys
import time
import urllib.request

sys.path.insert(0, "/home/jovyan/work/pipeline")
from kloudkart import config  # noqa: E402

spark = config.spark_session("kk-improvement")
app = spark.sparkContext.applicationId
UI = f"http://localhost:4040/api/v1/applications/{app}"
hi = spark.sql("select max(day) d from lake.kk.daily_category_metrics").first().d
lo = spark.sql(f"select date_sub(date'{hi}', 89) d").first().d
Q = {
    "from_events": f"""select to_date(event_ts) day, category, count(*) events,
        sum(cast(event_type='view' as int)) views, sum(cast(event_type='cart_add' as int)) cart_adds,
        sum(cast(event_type='purchase' as int)) purchases
      from lake.kk.events where event_ts >= timestamp'{lo} 00:00:00' and event_ts < timestamp'{hi} 00:00:00' + interval 1 day
      group by 1, 2""",
    "from_summary": f"""select day, category, events, views, cart_adds, purchases
      from lake.kk.daily_category_metrics where day between date'{lo}' and date'{hi}'""",
}


def scan_metrics(exec_ids):
    out = {}
    for e in json.load(urllib.request.urlopen(UI + "/sql?details=true&length=10000")):
        if e["id"] in exec_ids:
            continue
        for n in e.get("nodes", []):
            if n["nodeName"].startswith("BatchScan"):
                for m in n.get("metrics", []):
                    out[m["name"]] = m["value"]
    return out


res = {"window": [str(lo), str(hi)]}
rows = {}
for name, q in Q.items():
    spark.sql(q).collect()  # warm-up
    times = []
    for _ in range(3):
        ids = {e["id"] for e in json.load(urllib.request.urlopen(UI + "/sql?length=10000"))}
        t0 = time.time()
        r = spark.sql(q).collect()
        times.append(round(time.time() - t0, 3))
    rows[name] = {(x.day, x.category): tuple(x)[2:] for x in r}
    res[name] = {"times_s": times, "median_s": statistics.median(times), "rows": len(r), "scan": scan_metrics(ids)}
    print(name, res[name], flush=True)
a, b = rows["from_events"], rows["from_summary"]
res["identical"] = a == {k: v for k, v in b.items() if k in a} and set(a) == {k for k, v in b.items() if v[0] > 0}
res["mismatches"] = sum(1 for k in a if a[k] != b.get(k))
print("identical", res["identical"], "mismatches", res["mismatches"])
json.dump(res, open("/home/jovyan/work/evidence/improvement/adwoa_90d.json", "w"), indent=1, default=str)

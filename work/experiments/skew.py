"""Key skew demonstration on the curated events (decisions/0004).

Two products carry 26M of 107M events. The pipeline joins events to products
with a broadcast, so product_id never drives a shuffle. Here the same join is
forced through a shuffle to show what the skew would cost and what fixes it:

  A  sort-merge join, AQE skew handling OFF
  B  sort-merge join, AQE skew handling ON (splits the hot partitions)
  C  broadcast join (what the pipeline does)

    spark-submit work/experiments/skew.py
Each variant: wall time and the join stage's task p50/max from the Spark UI.
"""
import json
import statistics
import sys
import time
import urllib.request

sys.path.insert(0, "/home/jovyan/work/jobs")
from pyspark.sql import functions as F  # noqa: E402

from kk import config  # noqa: E402

spark = config.spark_session("kk-skew", {"spark.sql.autoBroadcastJoinThreshold": "-1"})
app = spark.sparkContext.applicationId
UI = f"http://localhost:4040/api/v1/applications/{app}"
ev = spark.table("lake.kk.events").select("product_id", "event_type", "price_ghs")
pr = spark.table("lake.kk.products").select("product_id", "category", "list_price_ghs")


def stages_since(ids):
    st = [s for s in json.load(urllib.request.urlopen(UI + "/stages")) if s["stageId"] not in ids
          and s["status"] == "COMPLETE"]
    out = []
    for s in st:
        tasks = json.load(urllib.request.urlopen(f"{UI}/stages/{s['stageId']}/{s['attemptId']}/taskList?length=100000"))
        d = sorted(t["taskMetrics"]["executorRunTime"] / 1000 for t in tasks if t.get("taskMetrics"))
        if d:
            out.append({"stage": s["stageId"], "tasks": len(d), "p50_s": round(statistics.median(d), 2),
                        "max_s": round(d[-1], 2), "shuffle_read_mib": round(s["shuffleReadBytes"] / 2**20),
                        "spill_mib": round(s["memoryBytesSpilled"] / 2**20)})
    return out


res = {}
for name, conf, hint in [("A_smj_no_skew_handling", "false", None),
                         ("B_smj_aqe_skew_join", "true", None),
                         ("C_broadcast", "true", "broadcast")]:
    spark.conf.set("spark.sql.adaptive.skewJoin.enabled", conf)
    right = F.broadcast(pr) if hint else pr
    ids = {s["stageId"] for s in json.load(urllib.request.urlopen(UI + "/stages"))}
    t0 = time.time()
    # a per-row join that keeps every event, then a cheap aggregate (no partial-agg shortcut before the join)
    r = (ev.join(right, "product_id").groupBy("category")
         .agg(F.sum(F.col("price_ghs") - F.col("list_price_ghs")).alias("d"), F.count(F.lit(1)).alias("n"))
         .collect())
    wall = round(time.time() - t0, 1)
    st = stages_since(ids)
    worst = max(st, key=lambda x: x["max_s"])
    res[name] = {"wall_s": wall, "rows": sum(x.n for x in r), "stages": st, "slowest_task_stage": worst}
    print(name, wall, "s; slowest stage", worst, flush=True)
json.dump(res, open("/home/jovyan/work/evidence/skew/join_skew.json", "w"), indent=1)

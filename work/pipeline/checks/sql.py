"""Ad-hoc Spark SQL against the lake catalog: ./kloudkart sql "SELECT ..." [--json out.json]"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # work/pipeline
from kloudkart import config  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("query", nargs="+")
ap.add_argument("--json")
ap.add_argument("--rows", type=int, default=200)
a = ap.parse_args()
spark = config.spark_session("kk-sql")
for q in a.query:
    df = spark.sql(q)
    if a.json:
        with open(a.json, "w") as f:
            json.dump([r.asDict(recursive=True) for r in df.collect()], f, indent=1, default=str)
    df.show(a.rows, truncate=False)

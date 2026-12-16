"""Compare the live `main` of curated tables with an earlier snapshot, row for
row (EXCEPT ALL both ways, every column). Used to show that a code change to
the rebuild publishes exactly the same rows.

    spark-submit work/experiments/verify_tables_identical.py <namespace> <out.json> table=snapshot_id ...
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
from kloudkart import config  # noqa: E402

ns, out = sys.argv[1], sys.argv[2]
spark = config.spark_session("kk-verify-identical")
res = {"namespace": ns}
for arg in sys.argv[3:]:
    t, snap = arg.split("=")
    name = f"{config.CATALOG}.{ns}.{t}"
    now = spark.table(name)
    then = spark.sql(f"SELECT * FROM {name} VERSION AS OF {int(snap)}")
    main = spark.sql(f"SELECT snapshot_id FROM {name}.refs WHERE name = 'main'").first()[0]
    res[t] = {"earlier_snapshot": int(snap), "main_snapshot": main,
              "rows_now": now.count(), "rows_then": then.count(),
              "only_now": now.exceptAll(then).count(), "only_then": then.exceptAll(now).count()}
    res[t]["identical"] = res[t]["only_now"] == 0 and res[t]["only_then"] == 0
print(json.dumps(res, indent=1))
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w") as f:
    json.dump(res, f, indent=1)

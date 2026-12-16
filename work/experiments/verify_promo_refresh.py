"""Check lake.<ns>.promo_performance against (1) a full rebuild computed now and
(2) an earlier snapshot of the table, all columns except computed_at.

    spark-submit work/experiments/verify_promo_refresh.py <namespace> <earlier_snapshot_id> <out.json>
"""
import json
import sys

sys.path.insert(0, "/home/jovyan/work/pipeline")
from pyspark.sql import functions as F  # noqa: E402

from kloudkart import config  # noqa: E402
from kloudkart.publish import promo  # noqa: E402

ns, snap, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
s = config.Settings(namespace=ns)
spark = config.spark_session("kk-verify-promo")
t = spark.table(s.t("promo_performance"))
cols = [f.name for f in t.schema.fields if f.name != "computed_at"]
full = promo.build(spark, s).select([F.col(f.name).cast(f.dataType) for f in t.schema.fields]).select(cols)
old = spark.sql(f"SELECT * FROM {s.t('promo_performance')} VERSION AS OF {snap}").select(cols)
cur = t.select(cols)
res = {"namespace": ns, "rows": cur.count(),
       "vs_full_rebuild": {"only_in_table": cur.exceptAll(full).count(), "only_in_full": full.exceptAll(cur).count()},
       "vs_snapshot": {"snapshot": snap, "only_now": cur.exceptAll(old).count(), "only_then": old.exceptAll(cur).count()},
       "properties": {r.key: r.value for r in spark.sql(f"SHOW TBLPROPERTIES {s.t('promo_performance')}").collect()
                      if r.key.startswith("kk.")}}
print(json.dumps(res, indent=1))
json.dump(res, open(out, "w"), indent=1)

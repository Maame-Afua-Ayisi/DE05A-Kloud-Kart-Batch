#!/usr/bin/env python3
"""Compare the single-machine alternative's CSV with Spark's promo_performance.

    tools/compare_alt.py <alternative.csv> <namespace> <out.json>
Exports lake.<namespace>.promo_performance through spark-sql in the Spark
container, then compares the 16 shared metrics per promotion. Baseline
averages are compared at Spark's 1-decimal rounding.
"""
import csv
import json
import subprocess
import sys
from decimal import ROUND_HALF_UP, Decimal

alt_csv, ns, out = sys.argv[1:4]
PAIRS = [("views", "views"), ("cart_adds", "cart_adds"), ("purchases", "purchases"), ("orders", "orders"),
         ("units", "units"), ("gross", "gross_ghs"), ("discount", "discount_ghs"), ("net", "net_revenue_ghs"),
         ("gift_value", "free_gift_value_ghs"), ("day_net", "day_net_revenue_ghs"),
         ("base_views", "base_views"), ("base_cart_adds", "base_cart_adds"), ("base_purchases", "base_purchases"),
         ("base_orders", "base_orders"), ("incremental_net", "incremental_net_revenue_ghs"),
         ("pays_for_itself", "pays_for_itself")]
cols = ", ".join(sorted({"promo_code", *[b for _, b in PAIRS]}))
fields = ", ".join(f"'{c}', {c}" for c in cols.split(", "))
q = f"SELECT to_json(named_struct({fields})) FROM lake.{ns}.promo_performance"
raw = subprocess.run(["docker", "compose", "exec", "-T", "spark", "spark-sql", "-S", "-e", q],
                     capture_output=True, text=True, check=True).stdout
spark = {r["promo_code"]: r for r in (json.loads(l) for l in raw.splitlines() if l.startswith("{"))}
alt = {r["promo_code"]: r for r in csv.DictReader(open(alt_csv))}


def norm(a, b, k):
    if k == "pays_for_itself":
        return str(a).lower() == str(b).lower()
    da, db = Decimal(str(a)), Decimal(str(b))
    if k.startswith("base_"):
        q = Decimal("0.1")
        return da.quantize(q, ROUND_HALF_UP) == db.quantize(q, ROUND_HALF_UP)
    return abs(da - db) <= Decimal("0.01")


diffs = [{"promo": p, "metric": a, "alternative": alt[p][a], "spark": spark[p][b]}
         for p in sorted(alt) if p in spark for a, b in PAIRS if not norm(alt[p][a], spark[p][b], a)]
res = {"alternative": alt_csv, "namespace": ns, "promos_alternative": len(alt), "promos_spark": len(spark),
       "only_in_one": sorted(set(alt) ^ set(spark)), "metrics_compared": len(PAIRS), "differences": diffs}
json.dump(res, open(out, "w"), indent=1)
print(f"{len(alt)} vs {len(spark)} promos, {len(PAIRS)} metrics, {len(diffs)} differences, "
      f"only in one: {res['only_in_one']}")
for d in diffs[:10]:
    print(d)

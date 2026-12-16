"""Count what the generator wrote, from Parquet footers only (no data pages read).

Read-only: opens files for their footer metadata, writes nothing under the data root.
Run inside the Spark container, e.g.
    docker compose exec -T spark python - history scale_2.0 < tools/count_generated.py
Prints one JSON object per root.
"""
import json
import os
import sys

import pyarrow.parquet as pq

BASE = "/home/jovyan/data"


def count(root):
    top = os.path.join(BASE, root)
    out = {"root": top, "parquet_files": 0, "bytes": 0, "clickstream_files": 0,
           "clickstream_rows": 0, "resend_files": [], "resend_rows": 0,
           "order_files": 0, "order_rows": 0, "other_parquet": {}}
    for d, _, files in os.walk(top):
        for f in sorted(files):
            p = os.path.join(d, f)
            if not f.endswith(".parquet"):
                continue
            out["parquet_files"] += 1
            out["bytes"] += os.path.getsize(p)
            rows = pq.ParquetFile(p).metadata.num_rows
            rel = os.path.relpath(p, top)
            if rel.startswith("clickstream/"):
                out["clickstream_files"] += 1
                out["clickstream_rows"] += rows
                if "resend" in f:
                    out["resend_files"].append(rel)
                    out["resend_rows"] += rows
            elif rel.startswith("orders/"):
                out["order_files"] += 1
                out["order_rows"] += rows
            else:
                out["other_parquet"][rel] = rows
    out["generator_events"] = out["clickstream_rows"] - out["resend_rows"]
    out["gb"] = round(out["bytes"] / 1e9, 2)
    return out


for r in sys.argv[1:]:
    print(json.dumps(count(r)))

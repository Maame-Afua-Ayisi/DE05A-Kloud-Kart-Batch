#!/usr/bin/env python3
"""The cheaper alternative, actually run: Adwoa's promotion report rewritten
for one ordinary machine (the 2 GB / 2 CPU "laptop" container), with the same
cleaning rules as the Spark pipeline. No Spark, no cluster.

    python promo_report_lowmem.py --data /home/jovyan/data/history [--data <2nd root> ...] \
        --out /home/jovyan/work/evidence/alternative/report.csv

How it stays inside 2 GB where the original dies:
  * reads only the columns it needs (columnar Parquet), batch by batch;
  * pass 1 reads one column (event_ts) to find the days the shop traded;
  * pass 2 keeps only rows inside promotion / comparison windows (~5% of rows);
  * money in integer pesewas, ids parsed to integers, vocabularies to small codes.

Several --data roots are processed as one larger history (ids are offset per
root), which is how the triple-volume test is run.
It produces the promotion report only, not the curated, correctable,
time-travel history; that difference is the point of ADR 0001.
"""
import argparse
import datetime as dt
import glob
import os
import resource
import time

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.dataset as ds
import pyarrow.parquet as pq

US = 1_000_000
DAY = 86_400 * US
TYPES = {"page_view": 0, "view": 0, "search": 1, "cart_add": 2, "add_to_cart": 2, "wishlist": 3, "purchase": 4}
LAG, TOL = 3600 * US, 600 * US      # gateway lag rule, as in the Spark pipeline
BULK = 100001


def ts_us(arr):
    return pc.cast(pc.cast(arr, pa.timestamp("us")) if arr.type.tz is None else arr, pa.int64())


def click_files(root):
    return sorted(glob.glob(f"{root}/clickstream/**/*.parquet", recursive=True))


def batches(files, columns):
    """Yield record batches; each file read with its own physical schema."""
    for f in files:
        pf = pq.ParquetFile(f)
        cols = [c for c in columns if c in pf.schema_arrow.names]
        for b in pf.iter_batches(batch_size=262_144, columns=cols):
            yield f, b


def parse_int_id(arr, prefixes):
    s = arr
    for p in prefixes:
        s = pc.replace_substring_regex(s, f"^{p}", "")
    return pc.cast(s, pa.int64())


def merge(intervals):
    iv = sorted(intervals)
    out = []
    for s, e in iv:
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    a = np.array(out, dtype=np.int64)
    return a[:, 0], a[:, 1]


def in_union(t, starts, ends):
    i = np.searchsorted(starts, t, side="right") - 1
    ok = i >= 0
    ok[ok] = t[ok] < ends[i[ok]]
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", action="append", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t0 = time.time()
    root0 = a.data[0]
    prod = pq.read_table(f"{root0}/reference/products.parquet").to_pandas()
    cat_of = dict(zip(prod.product_id, prod.category))
    list_p = dict(zip(prod.product_id, (prod.list_price_ghs.astype(float) * 100).round().astype(np.int64)))
    promos = pd.read_csv(f"{root0}/reference/promotions.csv", dtype=str)
    promos["s"] = pd.to_datetime(promos.starts_at_local).astype("datetime64[us]").astype(np.int64)
    promos["e"] = pd.to_datetime(promos.ends_at_local).astype("datetime64[us]").astype(np.int64)

    # pass 1: which days traded normally (>= 20% of the median day's events;
    # the cut-over days are not empty, so "has events" is the wrong test)
    per_day = {}
    rows_pass1 = 0
    for root in a.data:
        for _, b in batches(click_files(root), ["event_ts"]):
            d, n = np.unique(ts_us(b.column(0)).to_numpy() // DAY, return_counts=True)
            for k, v in zip(d.tolist(), n.tolist()):
                per_day[k] = per_day.get(k, 0) + v
            rows_pass1 += b.num_rows
    med = sorted(per_day.values())[len(per_day) // 2]
    active = {k for k, v in per_day.items() if v >= 0.2 * med}
    print(f"pass 1: {rows_pass1:,} events, {len(active)} active days, {time.time() - t0:,.0f}s", flush=True)

    # comparison days: same weekday, nearest 2 before + 2 after, no promo, not dark
    promo_days = set()
    for p in promos.itertuples():
        d = p.s // DAY
        while d * DAY < p.e:
            promo_days.add(d)
            d += 1
    win = []   # (promo_code, role, day, start, end, category)
    for p in promos.itertuples():
        d0, off, ln = p.s // DAY, p.s % DAY, p.e - p.s
        win.append((p.promo_code, "promo", d0, p.s, p.e, p.category))
        bef, aft = [], []
        for k in range(1, 9):
            for side, sg in ((bef, -1), (aft, 1)):
                d = d0 + sg * 7 * k
                if len(side) < 2 and d in active and d not in promo_days:
                    side.append(d)
        for d in sorted(bef + aft):
            win.append((p.promo_code, "baseline", d, d * DAY + off, d * DAY + off + ln, p.category))
    W = pd.DataFrame(win, columns=["promo_code", "role", "day", "ws", "we", "category"])
    starts, ends = merge(list(zip(W.ws, W.we)))

    cats = sorted(set(cat_of.values()))
    cat_code = {c: i for i, c in enumerate(cats)}
    pid_cat = np.full(max(cat_of) + 1, -1, np.int8)
    for k, v in cat_of.items():
        pid_cat[k] = cat_code[v]
    pid_list = np.zeros(max(cat_of) + 1, np.int64)
    for k, v in list_p.items():
        pid_list[k] = v

    # pass 2: events inside any window (+ every purchase event's time, for the gateway rule)
    E = {k: [] for k in ("eid", "cat", "typ", "t")}
    B = {"oid": [], "pt": []}
    for ri, root in enumerate(a.data):
        for f, b in batches(click_files(root), ["event_id", "product_id", "event_type", "event_ts", "order_id"]):
            t = ts_us(b.column("event_ts")).to_numpy()
            pm = pc.equal(b.column("event_type"), "purchase")
            if pc.any(pm).as_py():
                pb = b.filter(pm)
                B["oid"].append(parse_int_id(pb.column("order_id"), ["KK-"]).to_numpy() + ri * 10**12)
                B["pt"].append(ts_us(pb.column("event_ts")).to_numpy())
            m = in_union(t, starts, ends)
            if not m.any():
                continue
            mb = b.filter(pa.array(m))
            et = mb.column("event_type").to_pylist()
            E["typ"].append(np.array([TYPES[x] for x in et], dtype=np.int8))  # KeyError = unknown vocabulary: stop
            E["eid"].append(parse_int_id(mb.column("event_id"), ["ev", "E"]).to_numpy() + ri * 10**12)
            pid = pc.fill_null(mb.column("product_id"), 0).to_numpy().astype(np.int64)
            E["cat"].append(np.where(pid > 0, pid_cat[pid], -1).astype(np.int8))
            E["t"].append(t[m])
    E = {k: np.concatenate(v) for k, v in E.items()}
    n_kept = len(E["t"])
    _, first = np.unique(E["eid"], return_index=True)         # platform re-send: keep one per event_id
    keep = np.sort(first)
    del E["eid"]
    E = {k: v[keep] for k, v in E.items()}
    o = np.argsort(E["t"], kind="stable")
    E = {k: v[o] for k, v in E.items()}
    print(f"pass 2: kept {n_kept:,} window events ({n_kept - len(E['t']):,} duplicates), {time.time() - t0:,.0f}s",
          flush=True)
    B = pd.Series(np.concatenate(B["pt"]), index=np.concatenate(B["oid"])).groupby(level=0).min()

    # orders: all lines, narrow types, latest export wins, gateway lag removed
    O = {k: [] for k in ("oid", "line", "pid", "qty", "price", "disc", "gift", "t", "app", "sale", "bulk", "exp")}
    files = [(ri, f) for ri, root in enumerate(a.data)
             for f in sorted(glob.glob(f"{root}/orders/export_date=*/*.parquet"))]
    for fi, (ri, f) in enumerate(files):
        t = pq.read_table(f, columns=["order_id", "line_no", "product_id", "quantity", "unit_price_ghs",
                                      "discount_ghs", "promo_code", "order_ts", "channel", "status",
                                      "customer_id", "exported_at"])
        cust = t.column("customer_id")
        if cust.type == pa.string():
            cust = pc.cast(pc.replace_substring_regex(cust, "^C", ""), pa.int64())
        O["oid"].append(parse_int_id(t.column("order_id"), ["KK-"]).to_numpy() + ri * 10**12)
        O["line"].append(t.column("line_no").to_numpy().astype(np.int16))
        O["pid"].append(t.column("product_id").to_numpy().astype(np.int32))
        O["qty"].append(t.column("quantity").to_numpy().astype(np.int32))
        O["price"].append((pc.cast(t.column("unit_price_ghs"), pa.float64()).to_numpy() * 100).round().astype(np.int64))
        O["disc"].append((pc.cast(t.column("discount_ghs"), pa.float64()).to_numpy() * 100).round().astype(np.int64))
        O["gift"].append(pc.fill_null(pc.equal(t.column("promo_code"), "FREEGIFT"), False).to_numpy(zero_copy_only=False))
        O["t"].append(ts_us(t.column("order_ts")).to_numpy())
        O["app"].append(pc.equal(t.column("channel"), "app").to_numpy(zero_copy_only=False))
        O["sale"].append(pc.invert(pc.is_in(t.column("status"), pa.array(["cancelled", "returned"]))).to_numpy(
            zero_copy_only=False))
        O["bulk"].append(cust.to_numpy() == BULK)
        O["exp"].append(np.full(t.num_rows, ts_us(t.column("exported_at")).to_numpy()[0] // 10**6, np.int64))
    O = {k: np.concatenate(v) for k, v in O.items()}
    raw_lines = len(O["t"])
    # latest export wins: sort by (oid, line, exported_at) and keep the last of each key
    o = np.lexsort((O["exp"], O["line"], O["oid"]))
    O = {k: v[o] for k, v in O.items()}
    last = np.ones(raw_lines, bool)
    last[:-1] = (O["oid"][1:] != O["oid"][:-1]) | (O["line"][1:] != O["line"][:-1])
    O = {k: v[last] for k, v in O.items()}
    pt = B.reindex(O["oid"]).to_numpy()
    del B
    lag = O["t"] - np.nan_to_num(pt, nan=-1e18).astype(np.int64)
    shift = O["app"] & (np.abs(lag - LAG) <= TOL)
    O["t"] = np.where(shift, O["t"] - LAG, O["t"])
    O["gift"] = O["gift"] & (O["price"] == 0)
    # Finance corrections (valid, de-duplicated, matching rows only)
    cr = pd.read_csv(f"{root0}/corrections/finance_corrections.csv", dtype=str).drop_duplicates()
    cr = cr[cr.groupby(["order_id", "line_no"]).correct_discount_ghs.transform("nunique") == 1]
    ckey = cr.order_id.str.replace("KK-", "").astype(np.int64) * 1000 + cr.line_no.astype(np.int64)
    cval = pd.Series((cr.correct_discount_ghs.astype(float) * 100).round().astype(np.int64).to_numpy(), index=ckey)
    okey = pd.Index(O["oid"] * 1000 + O["line"])
    hit = okey.get_indexer(cval.index)
    O["disc"][hit[hit >= 0]] = cval.to_numpy()[hit >= 0]
    O["net"] = O["qty"].astype(np.int64) * O["price"] - O["disc"]
    O["cat"] = pid_cat[O["pid"]]
    o = np.argsort(O["t"], kind="stable")
    O = {k: v[o] for k, v in O.items()}
    print(f"orders: {raw_lines:,} raw lines -> {len(O['t']):,} curated, {int(shift.sum()):,} time-fixed, "
          f"{time.time() - t0:,.0f}s", flush=True)
    day = O["t"] // DAY
    day_net = pd.Series(np.where(O["sale"], O["net"], 0)).groupby(day).sum()

    out = []
    for w in W.itertuples():
        i0, i1 = np.searchsorted(E["t"], [w.ws, w.we])
        j0, j1 = np.searchsorted(O["t"], [w.ws, w.we])
        ecat, etyp = E["cat"][i0:i1], E["typ"][i0:i1]
        sl = {k: v[j0:j1] for k, v in O.items()}
        if w.category != "ALL":
            em = ecat == cat_code[w.category]
            om = sl["sale"] & (sl["cat"] == cat_code[w.category]) & ~sl["gift"]
        else:
            em = np.ones(len(ecat), bool)
            om = sl["sale"] & ~sl["gift"]
        g = sl["sale"] & sl["gift"]
        out.append({"promo_code": w.promo_code, "role": w.role, "day": w.day,
                    "views": int((etyp[em] == 0).sum()), "cart_adds": int((etyp[em] == 2).sum()),
                    "purchases": int((etyp[em] == 4).sum()), "orders": len(np.unique(sl["oid"][om])),
                    "units": int(sl["qty"][om].sum()), "gross": int((sl["qty"][om].astype(np.int64) * sl["price"][om]).sum()),
                    "discount": int(sl["disc"][om].sum()), "net": int(sl["net"][om].sum()),
                    "gift_value": int((pid_list[sl["pid"][g]] * sl["qty"][g]).sum()),
                    "day_net": int(day_net.get(w.day, 0))})
    per = pd.DataFrame(out)
    pr = per[per.role == "promo"].set_index("promo_code")
    base = per[per.role == "baseline"].groupby("promo_code").mean(numeric_only=True)
    rep = pr.drop(columns=["role", "day"]).join(base.drop(columns=["day"]).add_prefix("base_"))
    for c in ("gross", "discount", "net", "gift_value", "day_net", "base_gross", "base_discount", "base_net",
              "base_gift_value", "base_day_net"):
        rep[c] = (rep[c] / 100).round(2)
    rep["incremental_net"] = (rep.net - rep.base_net).round(2)
    rep["pays_for_itself"] = (rep.incremental_net - rep.gift_value) > 0
    rep = rep.join(promos.set_index("promo_code")[["category", "discount_pct", "starts_at_local"]])
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    rep.reset_index().to_csv(a.out, index=False)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    print(f"wrote {len(rep)} promotions to {a.out} in {time.time() - t0:,.0f}s; peak RSS {peak:,.0f} MiB")


if __name__ == "__main__":
    main()

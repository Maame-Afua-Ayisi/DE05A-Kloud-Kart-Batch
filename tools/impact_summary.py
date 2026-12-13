"""Turn work/evidence/impact/history.json into a markdown table of each step's effect."""
import json
import sys

src = sys.argv[1] if len(sys.argv) > 1 else "work/evidence/impact/history.json"
d = json.load(open(src))
steps = [k for k in d if not k.startswith("_")]
codes = sorted(d[steps[0]])
M = ["views", "cart_adds", "purchases", "orders", "revenue_ghs"]
out = ["| Step | " + " | ".join(M) + " | promos changed |", "|---" * (len(M) + 2) + "|"]
prev = None
for s in steps:
    tot = {m: sum(d[s][c][m] for c in codes) for m in M}
    if prev is None:
        cells = [f"{tot[m]:,.0f}" for m in M] + ["-"]
    else:
        ch = sum(any(abs(d[s][c][m] - d[prev][c][m]) > 0.005 for m in M) for c in codes)
        cells = [f"{tot[m] - sum(d[prev][c][m] for c in codes):+,.0f}" for m in M] + [str(ch)]
    out.append(f"| {s} | " + " | ".join(cells) + " |")
    prev = s
A, G = steps[0], steps[-1]
out += ["", f"Final (step {G[0]}): " + ", ".join(f"{m} {sum(d[G][c][m] for c in codes):,.0f}" for m in M), ""]
out += ["| Promo | views A→G | orders A→G | revenue A→G (GHS) | revenue change |", "|---|---|---|---|---|"]
rows = sorted(codes, key=lambda c: -abs(d[G][c]["revenue_ghs"] - d[A][c]["revenue_ghs"]))
for c in rows[:12]:
    a, g = d[A][c], d[G][c]
    pct = (g["revenue_ghs"] - a["revenue_ghs"]) / a["revenue_ghs"] * 100 if a["revenue_ghs"] else float("nan")
    out.append(f"| {c} | {a['views']:,} → {g['views']:,} | {a['orders']:,} → {g['orders']:,} | "
               f"{a['revenue_ghs']:,.2f} → {g['revenue_ghs']:,.2f} | {pct:+.1f}% |")
zero = [c for c in codes if d[A][c]["views"] == 0 and d[G][c]["views"] > 0]
out += ["", f"Promotions whose views the analyst script reports as 0 but are not: {len(zero)} of {len(codes)}"]
print("\n".join(out))

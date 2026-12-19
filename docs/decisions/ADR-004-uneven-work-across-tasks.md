# ADR-004: Broadcast the product table so hot products never drive a shuffle, and accept the raw files' size skew

- **Status:** Accepted
- **Date:** 2026-12-13
- **Decision owner:** Maame Ayisi, data engineer (Lab 05A, cohort_1)

## Context

The data has two kinds of uneven work, and they need different answers. Evidence: stage reports
`work/evidence/final/full_warm1.md` and `work/evidence/volume_3x/spark_full_3x.md`; inventory in
`work/evidence/diagnosis/history.json`; join experiment in `work/evidence/skew/` (`work/experiments/skew.py`, 3 runs).

**Input skew: raw files of very different sizes.** Parquet is split by row group, so one legacy file is one or two
big tasks and one platform file a tiny one.

| Raw folder | Files | Median file | Files under 1 MB |
|---|---|---|---|
| Legacy clickstream `year=*/month=*` | 30 | 30.4 MiB (≈1.5M rows, ≤ 2 row groups) | 1 |
| Platform clickstream `ingest_date=*` | 9,199 | 33 KiB (≈1,355 rows) | 8,846 |
| Order exports | 25 | 3.8 MiB | 0 |

| Stage (full rebuild) | 1× task p50 / max | max/p50 | 3× task p50 / max | max/p50 |
|---|---|---|---|---|
| Raw scan (`collect`) | 0.23 / 23.2 s | 99 | 0.30 / 24.7 s | 82 |
| Curation scan | 0.19 / 16.5 s | 88 | 0.28 / 18.6 s | 66 |

The slowest task (one legacy file, about 25 s) sits inside stages of 100–300 s with 300–600 tasks on 4 cores: the
many small tasks keep the other 3 cores busy. At 3× the ratio falls, because there are more small files to fill in.

**Key skew: hot products.** Product 10846 has 14,489,645 events (13.5%) and 10043 has 11,649,826 (10.8%), out of
1,201 distinct values. Any shuffle keyed by `product_id` puts a quarter of the data into one or two tasks.

Experiment: join events to products *through a shuffle* (broadcast off), then aggregate; 4 CPU / 6 GiB, 1×, single
runs.

| Run | Settings | A: sort-merge, skew handling off | B: AQE skew-join on | C: broadcast (the pipeline) |
|---|---|---|---|---|
| 1 | pipeline settings | 34.0 s; join stage 5 tasks (p50 14.7 s, max 21.9 s) | 28.1 s; same 5 tasks, no split | **9.3 s**, no shuffle |
| 2 | coalescing off (64 tasks), threshold 16 MB | 25.5 s; one task reads 15.05M rows vs p50 0.89M (16.9×) | 23.0 s; not split | 8.5 s |
| 3 | as 2, skew factor 2, threshold 4 MB, advisory 1 MB | 25.3 s; max 9.4 s | 22.4 s; 70 tasks, one partition split, **the 15.05M-row task still whole** | 8.8 s |

AQE's skew-join rule measures partitions in *compressed* shuffle bytes. A partition dominated by one repeated
`product_id` compresses extremely well: the 15.05M-row partition is 3.46 MiB, only 1.7× the median, so AQE never
sees it as skewed. In run 3 it split a different partition (6.22 MiB, 12.9M rows) and left the worst one alone.

The pipeline's own shuffles are keyed on even keys: event de-duplication on `event_id` (max/p50 1.5 at 1×, 1.2 at
3×), the event write by day (1.1 / 1.5; Black Friday and December are big days), the latest-export window on
`(order_id, line_no)` (1.0 / 1.6).

## Decision

We broadcast the 1,200-row product table so that `product_id` never drives a shuffle, keep AQE skew-join on only as a
safety net, and accept the input-file and day skew instead of repartitioning or salting the raw read.

## Alternatives considered

### Alternative A: Rely on AQE's skew-join handling

- **How it would work:** Leave the join shuffled and let `spark.sql.adaptive.skewJoin.enabled` split hot partitions.
- **Why it is attractive:** No code; it is on by default in `config.py`.
- **Why rejected:** Measured above: it judged the 15M-row partition by its 3.5 MiB compressed size and did not
  split it, even with aggressive thresholds. Broadcast was 2.5–3.7× faster than every shuffled variant.

### Alternative B: Salt the hot product keys

- **How it would work:** Spread the 2 hot `product_id`s over N sub-keys on the event side and replicate them N times
  on the product side.
- **Why it is attractive:** Works for a dimension too big to broadcast.
- **Why rejected:** Not needed while the dimension is 1,200 rows; broadcast removes the shuffle entirely. Kept as
  the plan if a large dimension keyed by product or customer appears.

### Alternative C: Repartition the raw read to even out file sizes

- **How it would work:** `repartition()` right after reading the raw exports, or rewrite them into even files.
- **Why it is attractive:** Even tasks; no 25-second tail.
- **Why rejected:** Rewriting the raw files is forbidden (they are evidence). A repartition adds a full shuffle of
  100M+ rows to remove a tail of about 20 s.

## Consequences

- **What this buys:** The hot products cost nothing; the pipeline's shuffles stay at max/p50 ≤ 1.6 at 1× and 3×;
  no extra shuffle on the raw read. The raw small-file problem is fixed where it matters, in the curated layout
  (about 730 daily files of 2–3 MiB instead of 9,199 of 33 KiB; ADR-002).
- **What this costs:** One task per legacy file still runs about 25 s; the day-keyed write is mildly uneven around
  Black Friday and December.
- **What it costs the client if I am wrong:** If the product table grew past the broadcast threshold without anyone
  noticing, the join would shuffle and one task would carry a quarter of the events: slower rebuilds, not wrong
  numbers.
- **What would make me revisit this:** A dimension join too big to broadcast, keyed by product or by customer (the
  reseller account is 35% of sales); legacy-style monthly files arriving again with one row group per file, so one
  file would set the stage time.

## What this survives

- **3× volume:** the scan stages' max/p50 fell (99 → 82, 88 → 66) and the keyed shuffles stayed at 1.2–1.6.
- **Aggressive AQE thresholds** (run 3): still not split, which is why the decision does not depend on AQE.
- **Black Friday and the December peak** (6.79M events in one month): the day-distributed write stays at
  max/p50 1.1–1.5.

# Improvement beyond the brief: a ready-made day × category summary

**What:** the Iceberg table `kk.daily_category_metrics`, one row per day and category. It holds:

- activity: events, views, searches, cart adds, wishlists, purchases, sessions;
- sales: orders, units, gross, discount, net revenue and free-gift lines, counting only real sales (no returns,
  no cancellations, no free gifts in the sales figures);
- `promo_active`: whether a promotion touched the day.

It is built from the curated tables by every rebuild, and refreshed for the month by every month reprocess
(`work/pipeline/kloudkart/publish/promo.py`, `refresh_daily`). `./kloudkart summaries` rebuilds it after a rollback.

**Who it is for:** Adwoa. Her change request (CR-2) was "the last 90 days, by day and category". CR-2 changed the
event table's partitioning so that such a query reads only 90 daily partitions (ADR 0006). This improvement goes one
step further: the question she asks most often is answered without touching the 100M-row event table at all.

## Measured effect

`work/experiments/improvement.py`, 4 CPU / 6 GiB Spark container, 1× data. The window is the last 90 days in the
summary (2026-07-04 to 2026-10-01; the last day holds only the 470 edge-of-export events kept as a decoy in
`data_findings.md`). One discarded warm-up, then 3 timed runs; bytes come from Iceberg's scan metrics
in the Spark UI. Evidence: `work/evidence/improvement/adwoa_90d.json`.

| Same question: events, views, cart adds, purchases per day and category, last 90 days | From curated events (already day-partitioned after CR-2) | From `daily_category_metrics` |
|---|---|---|
| Median time (3 runs) | 1.517 s (1.792, 1.517, 1.498) | **0.086 s** (0.095, 0.086, 0.082) |
| Data files read | 90 file splits; 611 files skipped | 4; 21 skipped |
| Bytes read | 255,404,328 (244 MiB) | **34,053 (33 KiB)** |
| Rows produced by the table scan | 15,859,103 | 465 (whole files, before the day filter) |
| Result | 450 rows | 450 rows, **identical** (0 mismatches) |

About **18× faster and 7,500× less data read**, with the same answer: every one of the 450 day × category rows
matches in all four measures.

## What it costs

- **Build time:** in the full rebuild, the summary refresh is the stage that scans the curated events once
  (33.0 s of the 589 s run, `work/evidence/final/full_warm1.md`, stage 40). In a month reprocess only that month's
  rows are rewritten.
- **Storage:** small: the 90 days above are 34 KB of files (about 11 KB a month).
- **Consistency:** it is derived data. It is refreshed in the same run as the tables it comes from, and is tagged
  `last-good` with them, so a rollback of the facts is followed by `./kloudkart summaries` (runbook §4).
- **Limits:** it answers day × category questions only. Anything finer (an hour, a product, a city) still goes to
  the event table, which CR-2 already made cheap for a 90-day window.

## Why this, and not something bigger

It is one table, built with the same engine and code path as everything else, with no new service, scheduler or
dependency. It makes the most common recurring question cheap, and the brief's "avoid unnecessary technologies"
rules out anything heavier.

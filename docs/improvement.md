# Improvement beyond the brief: a ready-made day × category summary

## The problem it solves

Adwoa's change request (CR-2) said most of her questions now look at "the last 90 days, by day and by category".
CR-2 already re-partitioned the event table by day, so such a query reads only 90 daily partitions (ADR-002). But
it still scans about 16M event rows and 244 MiB every time she asks the same question, and the Module 5B live
pipeline will want the same daily figures as its historical baseline.

## What I built

The Iceberg table `kk.daily_category_metrics`, one row per day and category (partitioned by `months(day)`):

- activity: events, views, searches, cart adds, wishlists, purchases, sessions;
- sales: orders, units, gross, discount, net revenue and free-gift lines, counting only real sales (no returns, no
  cancellations, no free gifts in the sales figures);
- `promo_active`: whether a promotion touched the day.

It is built from the curated tables by every full rebuild and refreshed for the month by every month reprocess
(`work/pipeline/kloudkart/publish/promo.py`, `refresh_daily`). `./kloudkart summaries` rebuilds it after a
roll-back. It is tagged `last-good` together with the tables it comes from, so it is never out of step with them.

## What it is worth to Kloud Kart

Measured with `work/experiments/improvement.py` in the 4 CPU / 6 GiB Spark container on today's data: the last 90
days in the summary (2026-07-04 to 2026-10-01; the last day holds only the 470 edge-of-export events kept as a
decoy in `docs/data_findings.md`), one discarded warm-up, then 3 timed runs; bytes from Iceberg's scan metrics in
the Spark UI. Evidence: `work/evidence/improvement/adwoa_90d.json`.

| Same question: events, views, cart adds, purchases per day and category, last 90 days | From curated events (already day-partitioned after CR-2) | From `daily_category_metrics` |
|---|---|---|
| Median time (3 runs) | 1.517 s (1.792, 1.517, 1.498) | **0.086 s** (0.095, 0.086, 0.082) |
| Data files read | 90 file splits; 611 files skipped | 4; 21 skipped |
| Bytes read | 255,404,328 (244 MiB) | **34,053 (33 KiB)** |
| Rows produced by the table scan | 15,859,103 | 465 (whole files, before the day filter) |
| Result | 450 rows | 450 rows, **identical** (0 mismatches) |

- **For Adwoa:** her most common question answers about 18× faster and reads about 7,500× less data, with the same
  answer in every one of the 450 day × category rows and all four measures.
- **For Nana:** daily trends and "was this day unusual?" questions become a glance, not a job, and they already
  exclude returns, cancellations and free gifts the same way the promotion figures do.
- **For Module 5B:** a ready baseline per day and category to compare live traffic against, without scanning two
  years of events.

## What it cost

- **Build time:** 33.0 s of the 589 s full rebuild (`work/evidence/final/full_warm1.md`, stage 40), the stage that
  scans the curated events once. A month reprocess rewrites only that month's rows.
- **Storage:** about 11 KB a month; the 90 days above are 34 KB of files.
- **Operation:** one more derived table to keep in step. It is refreshed in the same run as its sources and tagged
  with them; after a roll-back of the facts, `./kloudkart summaries` restores it (runbook §4).
- **Limits:** it answers day × category questions only. Anything finer (an hour, a product, a city) still goes to
  the event table, which CR-2 already made cheap for a 90-day window.
- **Why this and not something bigger:** one table, built with the same engine and code path as everything else; no
  new service, scheduler or dependency.

# ADR-002: Partition events by day and order lines by month, in large zstd files, and evolve the layout in place

- **Status:** Accepted
- **Date:** 2026-12-13 (events moved from monthly to daily partitions the same day, by Adwoa's change request CR-2)
- **Decision owner:** Maame Ayisi, data engineer (Lab 05A, cohort_1)

## Context

Who reads the tables:

- the promotion job: two-hour windows plus their comparison days;
- Adwoa (CR-2, mid-lab): "most of my questions now look at the last 90 days, by day and by category";
- the month reprocess: replaces one month atomically; the full rebuild rewrites everything;
- Module 5B, the live pipeline, which will append recent days.

The curated events are about 1.7–1.9 GB compressed; order lines about 110 MB. The raw clickstream arrives as 9,199
platform files with a median of 33 KB, so copying the raw layout would be the worst choice.

CR-2 arrived after two years of history were already written monthly. It had to land on the existing table
**without rewriting history**: old snapshots readable as they were, old files not rewritten to change a definition.

Copies of the event table, same rows, measured in the 4 CPU / 6 GiB container on the full history (first run plus
median of 3 warm; files and bytes from Iceberg's scan metrics; `work/evidence/layout/`):

| Layout | Files | Size | Median file | Write | 90 days by day × category | 90 days, one category | 2 h promo window | Full history by month |
|---|---|---|---|---|---|---|---|---|
| month, zstd | 32 | 1,860 MiB | 61 MiB | 139 s | 1.69 s, 4 files, 287 MiB | 0.77 s | 0.37 s, 79 MiB | 59.8 s |
| month, snappy | 33 | 2,654 MiB | 83 MiB | 132 s | 1.35 s, 414 MiB | 0.71 s | 0.39 s, 113 MiB | 61.2 s |
| month, gzip | 32 | 1,795 MiB | 58 MiB | 197 s | 1.46 s, 277 MiB | 0.88 s | 0.53 s | 60.0 s |
| **day, zstd (chosen)** | 732 | 1,626 MiB | 2.1 MiB | 186 s | **1.34 s, 91 files, 246 MiB** | 0.86 s | **0.20 s, 3.2 MiB** | **51.1 s** |
| day + category, zstd | 3,658 | 1,632 MiB | 0.36 MiB | 245 s | 1.24 s, 455 files | **0.35 s, 74 MiB** | 0.14 s | 39.5 s |
| month, 2 MB target ("small files") | 10,446 | 1,951 MiB | 0.18 MiB | 229 s | 2.92 s, 1,637 files | 2.03 s | 0.17 s | 66.0 s |
| the same, after compaction | 26 | 1,861 MiB | 78 MiB | +98 s | 1.34 s | 0.67 s | 0.39 s | 49.9 s |

Order lines: month/zstd, 24 files of 4.5 MiB, answers the 90-day query in 0.27 s and the full history in 0.61 s;
day/zstd, 728 files of 0.15 MiB, takes 0.28 s and 1.07 s.

## Decision

We partition `events` by `days(event_ts)` and `order_lines` by `months(order_ts)`, compress with zstd, and write
with a 256 MiB target file size and hash distribution by partition. We applied CR-2 as Iceberg partition
evolution (`REPLACE PARTITION FIELD months(event_ts) WITH days(event_ts)`), so existing files keep their monthly
layout and only new writes are daily.

## Alternatives considered

### Alternative A: Keep events by month

- **How it would work:** The original layout: 32 files of about 60 MiB.
- **Why it is attractive:** Fewest files, simplest planning, fastest write (139 s against 186 s).
- **Why rejected:** A promotion window reads a whole month (79 MiB) instead of one day (3.2 MiB, 25× less), and
  Adwoa's 90-day query reads 14% more bytes and runs about 20% slower. A full-history scan was not faster either
  (59.8 s against 51.1 s).

### Alternative B: Partition events by day and category

- **How it would work:** A second partition field on `category`.
- **Why it is attractive:** The fastest one-category query (0.35 s).
- **Why rejected:** 3,658 files of 0.36 MiB, writes 32% slower, and planning grows with file count. With only 4
  categories a one-category filter still opens 1 file in 4. Adwoa's "by category" need is met better by the
  `daily_category_metrics` summary (`docs/improvement.md`), which answers in kilobytes.

### Alternative C: Snappy or gzip instead of zstd

- **How it would work:** Change `write.parquet.compression-codec`.
- **Why it is attractive:** Snappy is the Spark default; gzip is the smallest.
- **Why rejected:** Snappy is 43% larger and not faster on these reads. Gzip is 3.5% smaller but writes 42% slower
  and reads slightly slower.

### Alternative D: Re-partition order lines by day too, as CR-2 literally asked

- **How it would work:** The same evolution on `order_lines`.
- **Why it is attractive:** One rule for both tables.
- **Why rejected:** The table is 108 MiB. Daily partitions make 728 files of 150 KB and a slower full-history
  query (1.07 s against 0.61 s) for no gain on Adwoa's query (0.28 s against 0.27 s).

### Alternative E: Apply CR-2 by rewriting the whole event table into days

- **How it would work:** `CREATE TABLE … AS SELECT` or a full rewrite into the new spec.
- **Why it is attractive:** One uniform layout immediately.
- **Why rejected:** It rewrites two years of history to change a definition, which the brief rules out, and it
  is unnecessary: Iceberg plans old monthly and new daily files together in one query.

## Consequences

- **What this buys:** A promotion window or one day of a month reprocess touches only its own days; about 730
  daily files of 2–3 MiB instead of 9,199 raw files of 33 KiB; the layout can change again without a rewrite;
  old snapshots stay readable with their own schema and layout.
- **What this costs:** Many smaller files than a monthly layout, so writes take longer (186 s against 139 s in the
  layout test); old monthly files stay pinned by the `cr-2026-12-before` tag (about 1.9 GB) until it is dropped.
- **What it costs the client if I am wrong:** If daily files prove too small as volume grows, or planning across
  them costs more than pruning saves, queries slow down. The fix is another partition evolution (for example
  months for older data), with no history rewrite.
- **What would make me revisit this:** 10× volume, category-only queries dominating, or Module 5B writing many
  small files per day (then compaction frequency, not the partition, is the first lever).

## What this survives

- **The CR-2 change itself** (run `change_requests-20261213T165527-c18c1b`,
  `work/evidence/change_requests/`): event snapshot id and all 35 data files unchanged by the ALTER; a 90-day
  count of 16,035,231 rows before and after, planned across both specs; a reprocess of 2026-09 wrote 30 daily files
  beside 34 monthly ones and gave the same month as before.
- **A real maintenance mistake.** The first general compaction after CR-2 rewrote all 31 old monthly files (1.65 GB)
  into 639 daily files in 211 s: Iceberg's `rewrite_data_files` treats every file of an older spec as a candidate.
  No data changed (107,493,893 rows, ids unique), but it was the history rewrite CR-2 was meant to avoid.
  Maintenance now compacts only the last 35 days (`--since-days`); a wider rewrite must be asked for with
  `--where`. A second run confirmed it: 732 → 732 files.
- **A small-files misconfiguration.** With a 2 MB target the table became 10,446 files and the 90-day query 1.7×
  slower. The first compaction only halved the count, because compaction obeys the table's own target size. Fixing
  the target and compacting again gave 26 files and the original speed. So compaction is a safety net; the target
  size is the fix.

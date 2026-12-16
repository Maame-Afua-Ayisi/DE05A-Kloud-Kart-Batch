# ADR 0002: Layout of the curated tables (partitioning, file size, compression)

- **Status:** Accepted (2026-12-13). Revised the same day by change request CR-2 (events by day, see ADR 0006).
- **Evidence:**
  - builds: `work/evidence/layout/build.json`;
  - queries: `queries.json` (1 first run + median of 3 warm runs; files and bytes from Iceberg's scan metrics in the
    Spark UI);
  - compaction: `compact_ev_month_small_*.json`.
  - All measured in the 4 CPU / 6 GB Spark container on the full curated history: 107,493,893 events and
    5,089,479 order lines.

## Context

Who reads the tables:

- The promotion job reads two-hour windows plus comparison days.
- Adwoa's queries (CR-2) look at the last 90 days, by day and by category.
- Monthly reprocessing replaces one month atomically.
- Full rebuilds rewrite everything.

The constraints:

- The curated events are about 1.7–1.9 GB compressed; order lines are about 110 MB.
- The raw clickstream arrives as 9,199 platform files with a median size of 33 KB. Copying that layout into the
  curated tables would be the worst choice.

## Options measured

Event-table copies, same rows, different layout:

| Layout | Files | Size | Median file | Write | 90 days by day × category (warm) | 90 days, one category | 2 h promo window | Full history by month (warm) |
|---|---|---|---|---|---|---|---|---|
| month, zstd | 32 | 1,860 MiB | 61 MiB | 139 s | 1.69 s, 4 files, 287 MiB | 0.77 s | 0.37 s, 79 MiB | 59.8 s |
| month, snappy | 33 | 2,654 MiB | 83 MiB | 132 s | 1.35 s, 414 MiB | 0.71 s | 0.39 s, 113 MiB | 61.2 s |
| month, gzip | 32 | 1,795 MiB | 58 MiB | 197 s | 1.46 s, 277 MiB | 0.88 s | 0.53 s | 60.0 s |
| **day, zstd** | 732 | 1,626 MiB | 2.1 MiB | 186 s | **1.34 s, 91 files, 246 MiB** | 0.86 s | **0.20 s, 3.2 MiB** | **51.1 s** |
| day + category, zstd | 3,658 | 1,632 MiB | 0.36 MiB | 245 s | 1.24 s, 455 files | **0.35 s, 74 MiB** | 0.14 s | 39.5 s |
| month, 2 MB target ("small files") | 10,446 | 1,951 MiB | 0.18 MiB | 229 s | 2.92 s, 1,637 files | 2.03 s | 0.17 s | 66.0 s |
| the same, after compaction | 26 | 1,861 MiB | 78 MiB | +98 s | 1.34 s | 0.67 s | 0.39 s | 49.9 s |

Order-line copies:

| Layout | Files | Median file | 90 days revenue by day × category | Full history by month |
|---|---|---|---|---|
| **month, zstd** | 24 | 4.5 MiB | 0.27 s, 3 files, 16 MiB | **0.61 s** |
| day, zstd | 728 | 0.15 MiB | 0.28 s, 90 files, 17 MiB | 1.07 s |

## Decision

**Events: partition by `days(event_ts)` from CR-2 onwards.** This was `months(event_ts)` at first.

- A promotion window reads one day's file: 3.2 MiB instead of the month's 79 MiB, about 25× fewer bytes.
- Adwoa's 90-day query reads 14% fewer bytes and runs about 20% faster.
- A whole-history scan was not slower; it was faster here (51 s against 60 s). We did not dig into why. Day-sized
  files give more, smaller tasks for 4 cores, which is the likely reason.
- The files are small (about 2 MiB each, 730 files). That is a known cost of the decision, accepted because it is
  bounded: one file per day, about 1 GB/year.

**Not by category as well.**

- The one-category query was fastest (0.35 s), but the layout makes 3,658 files of 0.36 MiB. Writes took 32% longer,
  and planning grows with file count.
- There are only 4 categories, so a filter on one still has to open 1 file in 4.
- Revisit if the table grows 10× or category-only queries dominate.

**Order lines: keep `months(order_ts)`.**

- The whole table is 108 MiB. Daily partitions would make 728 files of 150 KB and a slower full-history query
  (1.07 s against 0.61 s), for no gain on the 90-day query (0.28 s against 0.27 s).
- This is the CR-2 "by day" request answered with evidence instead of applied blindly (ADR 0006).

**Compression: zstd.**

- Snappy is 43% larger and not faster on these reads.
- Gzip is 3.5% smaller, but writes 42% slower and reads slightly slower.

**Target file size: 256 MiB** (`write.target-file-size-bytes`) **with hash distribution by partition.** Each
partition is written by one task into as few files as possible.

- The small-files copy shows what happens otherwise: 10,446 files of 0.18 MiB, with the 90-day query 1.7× slower.
- The first compaction attempt halved the file count and changed nothing else. Compaction obeys the table's own
  target size, which was the misconfiguration. Fixing the target and compacting again gave 26 files and the original
  speed.
- So `./kloudkart maintenance` compaction is a safety net. The target size is the fix.

## Consequences

- Events are written as about 730 daily files, and full rebuild time includes writing them (runtime_report).
  Monthly reprocess replaces about 30 daily files.
- Older months stayed in the month layout until something rewrote them (ADR 0006). Iceberg reads both layouts in
  one query.
- **Cost if wrong:**
  - If daily files prove too small as volume grows, the partition can be changed again without a rewrite. This is the
    same mechanism as CR-2.
  - If the time spent planning across many files ever exceeds the time saved by pruning, `months` comes back for
    older data.

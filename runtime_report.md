# Runtime report: Kloud Kart curated history

Measurement method, from the learning path:

- the median of 3 warm runs, plus 1 cold run (Spark container restarted and the OS page cache dropped first);
- CPU and memory limits stated beside every figure;
- nothing else running at the same time;
- tuning changed one thing per run, and failed attempts are kept.

Every number below links to a raw log, JSON file or history-server stage report in `work/evidence/`. Times are wall
clock of `./kk …` (spark-submit start to exit) unless marked "job" (`pipeline_runs.seconds`, which excludes JVM
start-up).

The shared `templates.md` measurement template was not in the provided materials. This report uses the fields the
brief names: what, where, limits, runs, median, cold, evidence.

## 0. Environment

| | Spark | Pandas "laptop" |
|---|---|---|
| Container limits (verified with `docker inspect`) | 4 CPUs (NanoCpus 4e9), 6 GiB memory = memory+swap (no swap), shm 1 GiB | 2 CPUs, 2 GiB, no swap |
| Software | Spark 4.1.2 local[*], Java 21, Iceberg 1.11.0 runtime, Hadoop catalog `lake` | pandas 3.0.6, pyarrow 23.0.1, numpy 2.5.5 |
| Image | `kk-pyspark:4.1.2`, built from `docker/Dockerfile`: the pinned quay.io image could not be pulled here. Same limits, same compose file | same image |
| Host | 15 GiB RAM, local SSD; one experiment at a time | |
| Event logs | `/home/jovyan/lake/spark-events`, history server on :18080; stage tables made with `tools/stage_report.py` | |

**Data volume (scale 1.0, cohort_1):**

- 9,229 clickstream files (2.06 GB) holding 107,923,388 raw events;
- 25 order export files holding 5,310,290 raw lines;
- curated: 107,493,893 events (1.6–1.9 GB as Iceberg/zstd) and 5,089,479 order lines (108 MB).

## 1. The Pandas report fails: where, and how far it gets

The analyst's script, unchanged, was run by `tools/measure_container.py`. The tool polls the container's cgroup
every 0.25 s, records peak memory (cgroup usage and anonymous RSS) and reads the OOM-killed flag.

Evidence: `work/evidence/measurements.jsonl` and `work/evidence/baseline/*_memory.csv` (timelines).

| Data (generator events) | Limits | Result | Wall | Peak RSS | Peak cgroup |
|---|---|---|---|---|---|
| dev, 0.02 (2.16M) | 2 CPU / 2 GiB | ✅ report written | 50.5 s | 1.17 GiB | 1.20 GiB |
| 0.03 (3.22M) | 2 / 2 GiB | ✅ | 54.7 s | 1.51 GiB | 1.55 GiB |
| **0.04 (4.30M)** | 2 / 2 GiB | ✅ **largest surviving scale** | 68.8 s | **1.86 GiB** | 1.89 GiB |
| 0.05 (5.38M) | 2 / 2 GiB | ❌ exit 137, OOM-killed while reading the clickstream | 40.1 s | 1.96 GiB | 1.96 GiB |
| 0.1 (10.8M) | 2 / 2 GiB | ❌ 137, OOM | 32.9 s | 1.99 GiB | |
| **1.0, full history (107.5M)** | 2 / 2 GiB | ❌ **137, OOM after 27 s, still reading file 1 of the clickstream folder walk** | 27.3 s | 1.98 GiB | 2.00 GiB |
| 0.1 | "bigger laptop" 4 CPU / 6 GiB | ✅ | 113.0 s | 3.86 GiB | 3.99 GiB |
| 0.2 (21.5M) | 4 / 6 GiB | ❌ 137, OOM | 56.3 s | 5.97 GiB | |
| 1.0 | 4 / 6 GiB | ❌ 137, OOM | 38.7 s | 5.97 GiB | |

**Why it fails.** The script loads every clickstream file into one DataFrame with every column, and the orders the
same way, before computing anything. Memory grows linearly with events, at **0.31–0.32 GiB per million events** (a
fit through the five surviving runs).

- Extrapolated, the full history needs about **35 GiB** and 3× about **100 GiB**. *These are extrapolations, not
  measurements.*
- The "bigger laptop" (6 GiB) only reaches scale 0.1, about 10% of today's history.

The report's numbers are also wrong even where it survives (`data_findings.md`).

## 2. A single-machine alternative, actually run (for ADR 0001)

`work/alternative/promo_report_lowmem.py` is a rewrite of the same report, with the same corrections as the
pipeline. It uses pyarrow + numpy and stays inside the 2 GiB laptop:

- it reads only the columns it needs;
- it keeps only the events inside promotion or comparison windows, as small numeric arrays;
- it processes the orders as numeric arrays.

| Data | Limits | Result | Wall | Peak |
|---|---|---|---|---|
| 1.0 full history | 2 CPU / 2 GiB | ✅ first attempt OOM-killed at 55.8 s; after narrowing types, **exit 0** | **54.8 s** | cgroup 2.00 GiB (at the limit; RSS 1.76–1.99 GiB) |
| 3× (history + scale 2.0, ids namespaced per copy) | 2 / 2 GiB | ❌ exit 137, OOM-killed in pass 2 (pass 1, the day count over 323.9M events, finished in 24 s) | 131.0 s | cgroup 2.00 GiB (RSS 1.59 GiB) |
| 3× | "bigger laptop" 4 CPU / 6 GiB | ✅ exit 0; pass 2 kept 43.5M window events | **158.3 s** | cgroup 6.00 GiB (at the limit; RSS 5.29 GiB, own measure 5.53 GiB) |

(One more 3× attempt is in `measurements.jsonl` with exit code 2 after 0.6 s: I passed the interpreter name as the
script. It read no data.)

**Its output was checked against Spark's promotion table**, with `tools/compare_alt.py`: 74 promotions × 16
metrics, baseline averages compared at Spark's 1-decimal half-up rounding, money to the pesewa.

- 1×: 0 differences against `kk.promo_performance` (`work/evidence/alternative/compare_full.json`).
- 3×: 0 differences against `kk_3x.promo_performance` (`compare_3x.json`). Both apply only the first copy's
  Finance correction file (1,884 lines applied). The scale-2.0 copy's own file (3,685 rows) was applied by
  neither, so the work is the same on both sides; corrections are a small join, not a material part of the 3×
  timing.

**What it does not do:**

- no curated history for other questions;
- no month reprocess;
- no audit trail or time travel for corrections;
- no reconciliation table;
- no schema-contract stop.

And it sits right at the memory limit, so its peak is a fragile margin, not a comfortable one.

## 3. The same job in Spark: final numbers

The full rebuild covers:

- reference data;
- contract and preflight checks over all raw rows;
- events curated and written (`days(event_ts)`, about 730 files);
- order lines curated (latest export, gateway correction, Finance corrections) and written;
- reconciliation;
- the daily metrics and the promotion table.

| Job | Limits | Cold (container restarted, page cache dropped) | Warm runs | **Median warm** | Target | Held? |
|---|---|---|---|---|---|---|
| `./kk rebuild --full` (12-13, before the drill-B fix) | 4 CPU / 6 GiB | 655.1 s | 593.0 s, 571.7 s\*, 599.4 s | **593.0 s (9.9 min)** | < 20 min (1,200 s) | ✅ |
| `./kk rebuild --full` (12-14, **current code**, after the fix) | 4 / 6 GiB | 633.0 s | 521.2 s, 518.3 s, 529.1 s | **521.2 s (8.7 min)** | < 20 min | ✅ |
| `./kk rebuild --month 2025-12` (largest month, 6.79M events; 12-13, before the fix) | 4 / 6 GiB | 103.3 s | 97.9 s, 95.9 s, 94.6 s | **95.9 s (1.6 min)** | < 3 min (180 s) | ✅ |
| `./kk rebuild --month 2025-12` (12-14, **current code**) | 4 / 6 GiB | 118.7 s‡ | 123.1 s, 105.4 s, 101.0 s | **105.4 s (1.8 min)** | < 3 min | ✅ |
| … first run after a **host restart** (first read of the table files since the restart) | 4 / 6 GiB | 215.9 s | | | < 3 min | ❌ |
| `./kk rebuild --month 2025-12` (12-14, **partial promotion refresh**, commit 394f5dc) | 4 / 6 GiB | 85.6 s | 82.0 s, 80.3 s, 76.9 s | **80.3 s (1.3 min)** | < 3 min | ✅ |

‡ Cold under the method's conditions (container restarted, page cache dropped), taken after the table files had been
read once since the host restart. See the first-touch note below.

**Re-measured after the last code change.** After drill B, `rebuild.py` was reordered so that all contracts and
both preflights run before the first write (postmortem 2026-12-13-drill-b). The full rebuild was then re-timed with
the same method (`TAG=after_reorder tools/final_runs.sh full`, commit b11f357; `work/evidence/final/full_after_reorder_*`):

- **Same work:** shuffle 8,705 MiB, spill 1,344 / 51 MiB, and all 13 reconciliation lines identical to the 12-13 set.
- **Faster, but not because of the code:** 521.2 s median against 593.0 s. Stages the change did not touch are 13–26%
  faster too (de-duplication 126.0 → 106.2 s, event write 114.7 → 99.1 s, order-line window 16.9 → 12.5 s). The
  host had been restarted that morning; the 12-13 set ran after many hours of experiments. So the difference is the
  machine's state, which is not controlled here. The fair conclusion is that the reorder costs nothing measurable,
  and the run takes **8.7–9.9 min depending on the machine's state**, about half the target either way.
- The first cold attempt of the new set failed after 75.7 s on the schema contract: the drill-B script had put a
  test file into the raw history (postmortem 2026-12-14-drill-file-written-into-raw-history). It is not counted.
- **The month reprocess was re-timed too** (`TAG=after_reorder`, `work/evidence/final/month_2025-12_after_reorder*`):
  - median warm **105.4 s**, cold **118.7 s**, both inside the 3-minute target;
  - about 10% slower than the 12-13 set (95.9 / 103.3 s). The cause is not established: the same work was done
    (shuffle 564 MiB, no spill), and the host had just been restarted again;
  - **first run after a host restart: 215.9 s, over the target.** One stage explains it: the promotion-table scan
    over the whole curated history took 108.4 s instead of 12.7 s. Measured outside Spark, the table files read at
    **20 MiB/s on the first read after the restart, and 209 MiB/s on a later cold read** (raw files: 242 MiB/s).
    Dropping the page cache does not reproduce this; it is a property of the machine's storage after a restart
    (`work/evidence/final/disk_first_touch_2026-12-14.md`);
  - why it matters: the month job reads the *whole* curated history to refresh the promotion table, so its time
    depends on how fast the whole table can be read. This is the same weakness that makes it miss the target at 3×
    (§6.3), and it has the same fix: refresh only the promotions near the changed month.
- **Partial promotion refresh (commit 394f5dc).** The month job no longer recomputes the promotion table from the
  whole curated history. It recomputes only the promotions whose window or comparison days touch the reprocessed
  month (8 of 74 for 2025-12), reads only those days, and MERGEs the rows. It falls back to a full refresh when it
  cannot prove that is safe: the table is empty, the promotions or products changed (a stored fingerprint), or the
  fact tables moved by more than this one commit since the last refresh (stored snapshot ids). Results
  (`TAG=partial_promo`, `work/evidence/final/month_2025-12_partial_promo_*`):
  - median warm **80.3 s** against 105.4 s, cold **85.6 s** against 118.7 s;
  - the two 123-task full-history promotion stages (10.6 s + 8.1 s in the 105.4 s set) are gone from the stage report;
  - correctness: after the refresh the table equals a fresh full build in all 74 rows and every column except
    `computed_at`, and equals the table before the reprocess (`work/evidence/promo_refresh/verify_kk_2025-12.json`);
    unit tests cover the partial path, both fallbacks, and equality with a full build;
  - not measured: a run after a host restart. The month job now reads only about 2 months of curated history
    besides its own month, so it should be far less exposed to the first-read slowness above, but that is an
    expectation, not a measurement.
- **The 3× comparisons in §6 keep the 593.0 s baseline**, because it ran on the same day and machine state as the
  3× runs.

\* The wrapper's timing for warm2 was lost: the measuring shell hit a 30-minute background limit while the run was in
progress. The job completed, and the duration shown is the application duration from the history server (job:
564.9 s). See the note in `work/evidence/final/timings.jsonl`.

Earlier month reprocesses with v1 code (before tuning), all verified identical to the full build with no file outside
the month changed:

| Month | Time |
|---|---|
| 2025-11 | 103.6 s |
| 2026-03 | 110.9 s |
| 2026-04 | 105.4 s |
| 2026-09 (after CR-2) | 78.8 s job |

### Spark UI evidence: final full rebuild (warm1, `work/evidence/final/full_warm1.md`)

Application `local-1797189748506`, 589.4 s, 68 stages. The top stages by wall time:

| Stage | What it is | Wall s | Tasks | Shuffle read MiB | Shuffle write MiB | Spill mem / disk MiB | Task p50 / max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|
| 10 | events: de-duplicate by `event_id` (window) | 126.0 | 64 | 3,823 | 4,158 | 0 / 0 | 7.53 / 11.35 | 1.5 | 23% |
| 13 | events: write (`overwrite`), hash-distributed by day | 114.7 | 20 | 4,158 | 0 | 0 / 0 | 22.85 / 25.46 | 1.1 | 20% |
| 4 | events: preflight over all raw rows (`collect`) | 106.4 | 303 | 0 | 0 | 0 / 0 | 0.23 / 23.18 | 99.1 | 19% |
| 8 | events: raw scan + map to curated columns | 86.2 | 303 | 0 | 3,823 | 0 / 0 | 0.19 / 16.53 | 87.9 | 16% |
| 40 | summaries: scan of curated events (daily metrics / promotion table) | 33.0 | 123 | 0 | 343 | 0 / 0 | 1.02 / 2.32 | 2.3 | 6% |
| 25 | order lines: latest-export window | 16.9 | 5 | 133 | 169 | 1,344 / 51 | 13.18 / 13.56 | 1.0 | 3% |

Totals over all stages: shuffle 8,705 MiB read and written; spill 1,344 MiB in memory, 51 MiB to disk. The
input metric reports only 119 MiB. That under-counts what is read (the raw files alone are 2.06 GB), so it is not
used here; we did not establish why it under-counts. The stage descriptions are inferred from the stage order and
the shuffle sizes passed between stages: Spark names these stages only by an internal call site.

The month reprocess (`month_2025-12_warm2.md`, 92.8 s application) has no dominant stage. The largest are:

- the promotion-table refresh over curated events: 2 stages of about 10 s each, 123 tasks;
- the month's de-duplication: 9.7 s, 8 tasks;
- the month's preflight: 9.6 s.

The promotion table is always recomputed in full, because one changed month can change another promotion's
comparison days.

How to read it:

- **Two scans of the raw data.** The preflight (the `collect` stage, about 100 s) and the curation scan (about
  75 s) each read the 9,229 raw files. The preflight must finish before anything is written; that is the contract
  that makes "nothing was written" true. It reads only a few columns.
- **Two shuffles for events.** De-duplication by `event_id` (64 tasks, even: max/p50 about 1.6), then the hash
  distribution by day that Iceberg requires for the write (about 20–31 tasks, max/p50 about 1.2–1.4).
  Together they are about 45% of executor time.
- **Skew** appears only in the raw scans: max/p50 of 75–130. The cause is input files of very different sizes, not
  hot keys (ADR 0004).
- **Spill** is small after tuning: 1.3 GiB in memory, about 50 MiB to disk, all in the order-line de-duplication.

## 4. Tuning: one change at a time

Scratch namespace `kk_tune`, full rebuild, the same data each time. Stage reports are in
`work/evidence/tuning/<label>.md`; timings in `timings.jsonl`, notes in `notes.jsonl`.

Single-run noise: two identical-code runs (T2, T2b) and the spread of the final warm runs suggest **±20–30 s**.
Differences smaller than that are treated as "no change".

| Step | Hypothesis (from the previous stage report) | Change | Wall | Shuffle | Spill mem / disk | Verdict |
|---|---|---|---|---|---|---|
| v1 | first full build (before CR-2; monthly event files) | — | 702 s | 17.5 GB | 7.6 / 0.6 GB | baseline of the first version |
| T0 | as built after CR-2 (daily event files) | settings: 64 shuffle partitions, AQE, 128m advisory | **577 s** | 17.3 GB | 5.3 / 0.4 GB | new baseline |
| T1 | are my settings better than Spark's? | 200 partitions, 64m advisory (Spark defaults) | 600 s | 17.4 GB | 1.5 / 0.1 GB | +23 s: within noise. But **less spill**: AQE had squeezed the summary count-distinct into 6 tasks |
| T2 | the absolute `source_file` path on every row inflates the dedupe shuffle | store the path relative to the data root (`regexp_extract` per row) | 662 s†, 634 s (T2b) | 17.2 GB | 7.0 / 0.6 GB | ❌ **rejected, reverted.** Shuffle −0.6%: lz4 already compresses repeated paths. The regex costs CPU on 108M rows (scan stage 66 → 103 s) |
| T3 | `percentile_approx` over a decimal ratio is the costly part of preflight | mean of a double ratio (same 100× unit test) | 576 s | 17.3 GB | 7.0 / 0.6 GB | ✅ kept: preflight stage 114 → 97 s; total within noise |
| T4 | the 4–6 GB spill comes from too few tasks after AQE coalescing | advisory 64m | 580 s | 17.3 GB | **1.3 / 0.1 GB** | ✅ kept: spill −81%; the summary stage leaves the top list |
| T5 | a 9,199-task job just to list input files (29 s) | list on the driver (`parallelPartitionDiscovery.threshold`) | **549 s** | 17.3 GB | 1.3 / 0.1 GB | ✅ kept: the listing job is gone; −31 s |
| — | (T5's first attempt) | | failed at 410 s | | | ❌ **disk full**: see postmortem 2026-12-13. Repeated after clean-up |
| T6 | shuffle files (16 GB on disk at peak in the dedupe) will not fit at 3× | `spark.io.compression.codec=zstd` | 595 s | **8.7 GB** | 7.1 / 0.3 GB | ⚖️ shuffle −50% for +46 s CPU. Spill came back: AQE sizes by *compressed* bytes, so fewer, larger tasks |
| T7 | counter T6's coarser tasks | zstd + advisory 32m | 595 s | 8.7 GB | 1.3 / 0.05 GB | ✅ **chosen**: spill fixed, shuffle halved; +45 s against T5 |
| T8 (3×) | at 3× the de-duplication spills 65 GiB over 64 tasks (§6) | 192 shuffle partitions | killed at 881 s | — | none recorded | ❌ **process OOM-killed** (memory outside the 4 GiB heap). Not repeated; T7 kept. Postmortem 2026-12-13-oom-kill-3x-tuning |

† T2's first run overlapped with an ad-hoc query in its last seconds (operator error); T2b is the clean repeat.

**Why the final configuration is T7 and not the fastest (T5).**

- T5 is 45 s faster today. But at 3× its two de-duplication shuffles would hold about 48 GB of shuffle files on disk
  at once, more than the free disk. That is exactly the failure that already happened once.
- T7 halves that, and keeps a run at 10 minutes, half the target.

**Considered and not done:**

- **Removing the separate preflight scan.** This could be done with an Iceberg write-audit-publish branch: write to a
  branch, check, then publish. It would save about 100 s, at the cost of a more complex commit path. It is not needed
  for the targets.
- **One shuffle instead of two**, by de-duplicating within the write's day partitioning. Rejected: a re-sent event
  with a different timestamp across midnight would survive as a duplicate. Correctness wins over 2 minutes.

## 5. File-layout experiments (summary; full tables in ADR 0002)

| Question | Measured answer |
|---|---|
| Month vs day partitions, events | Day reads a promo window from 3.2 MiB instead of 79 MiB, and the 90-day query 20% faster. Whole-history scan 51 s vs 60 s → **day** (CR-2) |
| Day + category | 3,658 files of 0.36 MiB; one-category query 0.35 s vs 0.86 s; write +32% → **no** |
| Order lines by day | 728 files of 150 KB; no gain on 90 days, full scan 1.07 vs 0.61 s → **stay monthly** |
| zstd / snappy / gzip | snappy +43% bytes, gzip −3.5% bytes but +42% write time; reads similar → **zstd** |
| Small files (2 MB target, 10,446 files of 0.18 MiB) | 90-day query 2.92 s vs 1.69 s |
| … compaction with the bad target still set | 5,069 files; query still 2.95 s → ❌ failed attempt |
| … compaction after fixing the target to 256 MiB | 26 files; query 1.34 s → the target size is the fix, compaction the safety net |

## 6. Three times today's volume

The generator stops at scale 2.0, so "3×" is the full history plus a scale-2.0 copy, read together. The second copy's
ids get a prefix (`r1-`) so the copies do not collide (`KK_DATA_ROOT=history,scale_2.0`). In total that is
322,632,715 generator events.

### 6.1 Results

| Job | Limits | Result | Wall | Target | Held? |
|---|---|---|---|---|---|
| Spark full rebuild, final settings (T7) | 4 CPU / 6 GiB | ✅ reconciled: 323,925,352 raw = 322,632,715 curated + 1,292,637 duplicates; 15,931,445 order lines = 15,270,191 + 661,254 superseded; all checks 0 | **1,762.0 s (29.4 min)**, single run (job 1,752.7 s) | < 20 min | ❌ **missed by 9.4 min** |
| Spark full rebuild, T8: 192 shuffle partitions instead of 64 | 4 / 6 GiB | ❌ **process killed by the kernel for memory** at 881 s, in the de-duplication | — | | (postmortem 2026-12-13-oom-kill-3x-tuning) |
| Spark one month (2025-12, 20.3M events) | 4 / 6 GiB | ✅ reconciled | **220.8 s (3.7 min)**, single run after a container restart (page cache not dropped) | < 3 min | ❌ **missed by 41 s** |
| Spark one month, **partial promotion refresh** (12-14, commit 394f5dc) | 4 / 6 GiB | ✅ reconciled; promotion table 0 differences from a full build | **188.9 s** after a container restart (page cache not dropped, as above); warm 159.7, 160.3, 170.0 s, **median 160.3 s** | < 3 min | ⚠️ **warm holds (20 s margin); the restart run misses by 9 s** |
| Single-machine alternative (report only) | 2 CPU / 2 GiB | ❌ OOM-killed in pass 2 | 131.0 s | | |
| Single-machine alternative (report only) | 4 CPU / 6 GiB | ✅ 0 differences from `kk_3x.promo_performance` | 158.3 s, peak at the 6 GiB limit | | |

Evidence: `work/evidence/volume_3x/` (logs, `timings.jsonl`, stage reports `spark_full_3x.md`,
`spark_month_2025-12_3x.md`, `disk_used_mib.txt`), `work/evidence/tuning/T8_*`,
`work/evidence/incidents/2026-12-13_oom_t8_3x.txt`, `work/evidence/measurements.jsonl`,
`work/evidence/alternative/compare_3x.json`. Partial-refresh month runs: `work/evidence/volume_3x/spark_month_2025-12_3x_partial_promo_*`
(logs, stage reports, `timings.jsonl`), the full refresh that preceded them (`summaries_full_refresh_3x.log`, 454 s),
and `work/evidence/promo_refresh/verify_kk_3x_2025-12.json` (74 rows, 0 differences from a full build and from the
table before the four month runs).

The 3× runs are single runs, not median-of-3. Each full run takes 30 minutes and up to 29 GB of disk, and the
second attempt was the T8 experiment. The 1× noise band (±20–30 s) cannot turn a 9-minute miss into a pass; for the
month run, a 41-second miss is larger than the 1× month spread (94.6–103.3 s) but a repeat was not run.

The second copy's 3,685 Finance corrections were not applied in either Spark or the alternative (see §2).

### 6.2 What grew, and how (1× warm1 vs 3×, stage reports)

| Stage | 1× wall s | 3× wall s | Ratio | Note |
|---|---|---|---|---|
| Event de-duplication (window by `event_id`) | 126.0 | 502.0 | **4.0×** | the only super-linear stage: **65 GiB spilled in memory, 8.4 GiB to disk** (1×: 1.3 GiB / 0.05 GiB for the whole run). 64 tasks of 195 MiB compressed each no longer fit in execution memory |
| Preflight scan of all raw rows | 106.4 | 307.1 | 2.9× | linear |
| Raw scan + map to curated columns | 86.2 | 262.6 | 3.0× | linear |
| Event write | 114.7 | 313.3 | 2.7× | linear |
| Whole run | 593.0 (median) | 1,762.0 | 2.97× | shuffle 8.7 → 25.6 GiB (2.95×) |

Peak disk use during the 3× rebuild: **+29.1 GB** above the starting point (25.8 → 55.0 GB used, sampled every
15 s), of which 5.4 GB is the new tables.

**Month at 3×** (`spark_month_2025-12_3x.md`, 217.6 s application). The month's own work scaled about 2.5×
(de-duplication 9.7 → 25.9 s, write 8.3 → 22.9 s, preflight 9.6 → 23.2 s). The largest two stages, however, are now
the **promotion-table refresh over the whole curated history** (35.5 s + 28.3 s, 69 tasks each). That refresh
grows with the whole history, not with the month.

### 6.3 Could tuning alone meet the targets at 3×? (estimates, not measurements)

- **Full rebuild.** If the de-duplication scaled linearly (3 × 126 s = 378 s instead of 502 s), the run would take
  about 1,762 − 124 = **about 1,640 s (27 min)**. That is still over 20 minutes: the linear stages alone (two raw scans,
  the write) take about 880 s. Removing the separate preflight scan (write-audit-publish, §4) would save about
  300 s more: **about 1,340 s**, still over. The attempt to remove the spill (T8) was killed for memory.
  **Conclusion: on one 4-CPU / 6 GiB container, the full rebuild does not fit in 20 minutes at 3×.** It needs about
  1.5× more compute (more cores, or a second machine), which is where a real cluster begins to pay off (ADR 0001).
- **Month.** The estimate was: without the two full-history summary stages (64 s), about 155 s. **This change is now
  made and measured** (partial promotion refresh, §3 and §6.1): median warm **160.3 s**, close to the estimate, but
  the run straight after a container restart took **188.9 s** (application 185.6 s; the raw scan and preflight
  stages were 6.4 s and 5.0 s slower than warm). So at 3× the month is now *at* the target rather than inside it:
  20 s of margin warm, 9 s over after a restart. The remaining time is the month's own work (de-duplication 24.8 s,
  write 22.7 s, raw scans and preflight about 48 s in stages 2, 6 and 12), which grows with the month, not the history. The next steps
  would be write-audit-publish to drop the separate preflight scan (§4), or more cores; neither is done.


## 7. Did the targets hold?

| Target (brief) | 1× (today) | 3× |
|---|---|---|
| Full rebuild < 20 min | ✅ 521 s median warm on current code (12-14), 593 s on 12-13; cold 633 / 655 s | ❌ 1,762 s (29.4 min), single run |
| One-month reprocess < 3 min | ✅ **80.3 s median warm, cold 85.6 s with the partial promotion refresh**; before it 105.4 / 118.7 s (95.9 / 103.3 s on 12-13), and ⚠️ 215.9 s on the first run after a host restart | ⚠️ **160.3 s median warm (holds); 188.9 s after a container restart (misses by 9 s)**; before the change 220.8 s |
| Every raw row reconciled | ✅ | ✅ |
| Results identical to an independent implementation | ✅ 0 differences (74 × 16) | ✅ 0 differences |
| Single-machine alternative inside 2 GiB | ✅ at the limit (54.8 s) | ❌ OOM; ✅ in 6 GiB (158 s) |

**Today, both targets hold with margin** (rebuild at about half the budget, month at about 45% with the partial
promotion refresh). Before that change the month's first run after a machine restart took 215.9 s, because the storage
is slow to read the whole table for the first time; the month job no longer reads the whole table, but that case has
not been re-measured. **At 3× on the same container, the rebuild misses and the month is on the edge:** with the
partial promotion refresh (§6.3, now done) the month holds warm (160.3 s median) and misses by 9 s straight after a
container restart (188.9 s). The rebuild target needs more compute. The 3× rebuild figure is a single run and its §6.3 projections are labelled
as estimates; the 3× month figures with the partial refresh are one restart run plus three warm runs.


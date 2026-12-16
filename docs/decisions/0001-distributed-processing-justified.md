# ADR 0001: Is a distributed engine justified, at today's volume and at 3×?

- **Status:** Accepted (2026-12-13)
- **Deciders:** Data engineering (Lab 05A, cohort_1)
- **Evidence:** `runtime_report.md` §1, §2, §3, §6; `work/evidence/measurements.jsonl`,
  `work/evidence/alternative/`, `work/evidence/final/`, `work/evidence/volume_3x/`

## Context

The analyst's pandas report is killed by the out-of-memory killer on the 2 GiB laptop at today's volume. That alone
does not prove that a distributed engine is needed: the script is wasteful (it loads every column of every file
before computing anything). So two single-machine options were actually run before deciding, under the same pinned
container limits.

| Option | What was run | 1× (107.5M events) | 3× (322.6M generator events) |
|---|---|---|---|
| A. The pandas script, unchanged, on the 2 GiB laptop | `measure_container.py` | ❌ OOM after 27 s (largest surviving scale 0.04) | not run: fails at 1× |
| A′. The same script on a "bigger laptop", 4 CPU / 6 GiB | same | ❌ OOM (largest surviving scale 0.1) | not run |
| B. A careful single-machine rewrite (pyarrow + numpy, column pruning, window filtering) on 2 CPU / 2 GiB | `work/alternative/promo_report_lowmem.py` | ✅ 54.8 s, peak cgroup 2.00 GiB (at the limit) | ❌ OOM-killed after 131 s on 2 GiB; ✅ 158.3 s on 4 CPU / 6 GiB, again at the memory limit |
| C. Spark local mode + Iceberg, 4 CPU / 6 GiB | `./kloudkart rebuild --full` | ✅ 521–593 s median warm (two sets, runtime report §3), 633–655 s cold; 492 s with write-audit-publish (A/B, ADR 0007) | ✅ correct and reconciled, but 1,762 s (1,668 s with write-audit-publish): **misses the 20-min target**; month 220.8 s missed 3 min; with the partial promotion refresh and write-audit-publish 136.4 s median warm, 138.7 s after a restart (holds) |

Measured memory slope of A: 0.31–0.32 GiB per million events. Extrapolated (not measured): about 35 GiB at 1× and
100 GiB at 3×.

B's report matches Spark's promotion table on all 74 promotions and 16 metrics, at 1× and at 3×
(`tools/compare_alt.py`, 0 differences).

## Decision

Use **Spark (local mode, the pinned 4 CPU / 6 GiB container) writing Iceberg tables** for the curated history.
Do **not** move to a multi-machine cluster today. **Revisit when the history reaches about twice today's
volume**: the full rebuild then reaches the 20-minute limit on this container (see "Where it flips"). At 3× it
measurably misses the targets.

## Why — stated honestly

1. **"Distributed" here means one machine.** Spark in local mode runs on the same single box as B. What it buys is
   not more hardware. It buys:
   - execution that does not need the data to fit in memory: partitioned processing, shuffles to disk, spill
     (1× full rebuild: 8.7 GB of shuffle and 1.3 GB of spill inside a 6 GiB container);
   - the same code running on a cluster later, by changing the master URL and storage path, not the program.
2. **At 1×, B proves the promotion report alone does not need Spark.** It produces the right numbers in 55 s.
   But:
   - it sits at 100% of its memory limit. The first attempt was OOM-killed, and it survived only after narrowing
     types. That is not a margin we would run every month on;
   - it answers one question. The brief needs a curated, reconciled history that other questions (Adwoa's 90 days,
     Finance's corrections) can use, a month reprocess, audit and time travel for corrections, and
     schema/partition evolution without rewriting history. Those come from the table format (Iceberg), which
     needs an engine that writes it. Spark is the engine the platform provides and the course teaches.
3. **At 3×, the single-machine program B stops fitting the laptop** (OOM at 2 GiB). It only survives on a 6 GiB
   machine, and again at that machine's memory limit. Its memory grows with the events inside promotion windows,
   and nothing in its design can spill. Spark on the same 6 GiB finishes the whole pipeline, correct and reconciled,
   because it spills (65 GiB through memory, 8.4 GiB to disk) instead of dying.
4. **The targets hold with margin today.** Full rebuild 8.2 min median warm with write-audit-publish (8.7–9.9 min
   in the earlier timing sets) against 20; one month 1.2–1.5 min against 3, cold included (2.7 min on the first run after a
   machine reboot). Runtime report §3 and §7. **At 3× on this one container, the month holds (136.4 s median warm,
   138.7 s after a restart) and the rebuild does not (1,668 s = 27.8 min, one cold run).** So the justification at
   3× is "it still works and stays correct, and the month target holds", not "it is fast enough". Fast enough at 3×
   needs about 1.4× the compute for the rebuild (1,668 s / 1,200 s; runtime report §6.3 and §7).

## Where it flips

- **Towards less:** if the only need were the promotion report and volume stayed at today's level, B (or a
  single-node SQL engine) would be cheaper: 55 s and no JVM. We would choose that if the history requirements
  disappeared.
- **Towards more:** a cluster becomes worth it when one machine's **disk or time** runs out, not its memory.
  - Disk: the full rebuild's shuffle files peak at several GB per 100M events after zstd (a real disk-full incident
    happened before compression; see the postmortem). Measured at 3×: +29 GB at the peak of a full rebuild.
  - Time: the rebuild scales almost linearly with raw rows (2.97× time for 3× rows); only the de-duplication grew
    faster (4.0×, spill). **At about 2× today's volume** a single 4-CPU container reaches the 20-minute limit.
    Two linear estimates agree: from the slower, same-day-as-3× set, 2 × 593 s ≈ 20 min; from the current code's
    3× run, 1,200 s / (1,668 s / 3) ≈ 2.2× today's volume. From there the choice is a bigger machine or a cluster. The same program
    runs on either; only the launch settings change.
  - Memory: raising parallelism on the same 6 GiB container to remove the spill was tried and the process was
    killed (postmortem 2026-12-13-oom-kill-3x-tuning). More memory per core is part of the 3× answer, not only more
    cores.

## Costs we accept

- About 10 minutes of a 4-CPU machine for a full rebuild, against about 1 minute for B's report-only run.
- A JVM, a container image and Iceberg metadata to operate: maintenance (`./kloudkart maintenance`), snapshot expiry, a
  runbook.
- The engine's own overheads that do not shrink with the data: start-up (about 10 s), and until 12-14 a separate
  preflight scan of the raw data (about 100 s at 1×). It is now replaced by write-audit-publish (ADR 0007): rows go
  to an Iceberg branch, are audited there, and only then become visible. That keeps the guarantee that nothing bad
  is published, for about 18 s of audit instead of a second read of the raw data.

## Consequences

- Every performance claim is backed by a Spark UI / history-server stage report (`work/evidence/**/*.md`).
- B is kept in the repository as the independent cross-check of the promotion numbers, not as a production path.

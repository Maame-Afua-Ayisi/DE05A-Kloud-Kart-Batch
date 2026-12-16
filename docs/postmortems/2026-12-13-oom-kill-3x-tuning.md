# Postmortem: the 3× rebuild was killed for running out of memory

- **Date:** 2026-12-13, 20:44–21:12 UTC
- **Severity:** low. Scratch namespace `kk_3x` only; no published table affected.
- **Status:** resolved. The experiment was not repeated (see Actions).
- **Type:** real, unplanned incident. This is **not** one of the instructor's drills. It is, however, an unplanned
  case of the first drill's scenario ("a job killed mid-run"), handled with the runbook.
- **Evidence:** `work/evidence/incidents/2026-12-13_oom_t8_3x.txt` (kernel log, stage state, table state, disk);
  `work/evidence/tuning/T8_3x_partitions192.log`, `timings.jsonl`, `notes.jsonl`, `T8_disk_used_mib.txt`.

## Summary

At 3× volume the full rebuild took 29.4 minutes, beyond the 20-minute target. Its stage report showed the event
de-duplication spilling 65 GiB in memory and 8.5 GiB to disk across only 64 tasks. Tuning run T8 changed one thing:
192 shuffle partitions instead of 64, to make each task smaller.

The spill went away (no spill recorded in 134 completed tasks), but **the Spark process was killed by the kernel
for using more memory than the container allows**. At the kill, the process held 5.7 GB of memory in a 6 GB
container whose Java heap is set to 4 GB.

Because the process was killed with no chance to clean up:

- the run log kept a `RUNNING` row with no end row;
- Spark's scratch directory (21 GB of shuffle files) stayed on disk.

The curated tables were not damaged: no commit had been attempted.

## Timeline (UTC)

| Time | Event |
|---|---|
| 20:25:53 | The 3× rebuild (T7 settings) commits `kk_3x.events`: the last good state |
| 20:39:28 | `./kloudkart corrections` commits `kk_3x.order_lines` |
| 20:44:47 | T8 starts (`rebuild-20261213T204447-5cd850`, RUNNING row written); disk 31.3 GB used |
| 20:44:50 | Reference tables rewritten (same content), as every rebuild does first |
| ~20:59:20 | Kernel OOM killer kills the Java process during the de-duplication stage (134 of 192 tasks done); disk 52.2 GB used |
| 20:59 | `tools/tune_run.sh` records `status: failed` after 881 s, and runs its scratch clean-up (expire snapshots) |
| 21:05 | Operator finds a log that simply stops, and no Python traceback: the signature of a kill, not of an error |
| 21:06 | Host kernel log confirms: `Memory cgroup out of memory: Killed process (java) … anon-rss:5697152kB` |
| 21:06 | History server (incomplete application) shows where it died; table snapshots show nothing committed |
| 21:09 | Checked for data files written after the start: none for events or order lines |
| 21:11 | Run marked `ABANDONED` (runbook §2) |
| 21:12 | Found and removed the leaked 21 GB scratch directory, after confirming no Java process was alive. Disk back to 31.3 GB |

## Impact

- No published (`kk`) table touched. `kk_3x` stayed at its last good snapshots; readers saw nothing partial.
- One tuning experiment (about 15 minutes) lost. Not repeated (see Actions).
- For 13 minutes, 21 GB of disk was held by dead scratch files. With 18 GB left free, the next full rebuild would
  probably have failed for lack of disk: a second incident caused by the first.

## Root cause

**What is known:**

- The container limit is 6 GB, and the Java heap is 4 GB (`spark-defaults.conf`). Everything else the process uses,
  outside the heap, must fit in the remaining 2 GB. That includes network buffers for reading shuffle blocks, the
  native zstd compression buffers, thread stacks and the JVM itself.
- At 1× and at 3× with 64 partitions, that was enough. At 3× with 192 partitions it was not.

**What is not established:** which of these grew. The most likely candidate is the memory outside the heap used to
read shuffle data: there were 3× more, smaller blocks per task, each zstd-compressed. This was not measured; the
process was dead before anything could be inspected. We record it as a hypothesis, not a finding.

**Why it surprised us:** at 1× the trade was "more tasks = less spill" (T4, T7), and memory outside the heap never
came near the limit. That rule does not carry over unchanged to 3× on the same container.

## What went well

- **Atomic commits held again.** Nothing was half-written; no repair of table data was needed.
- **The run log and the runbook's §1–§2 worked as written** for a kill: RUNNING row, no end row, no live process
  → mark ABANDONED.
- **The history server kept the incomplete application**, so the exact stage and task count at the kill are on
  record.

## What went wrong

- The runbook did not mention Spark's **scratch directory**, which a killed process leaves behind. This one was 21 GB:
  more than any data file left by a killed write.
- The tuning runner checks success or failure, but not *why*. A kill leaves no Python traceback, so the log alone
  looked like a silent stop.

## Actions

| Action | Status |
|---|---|
| Runbook §2: after a kill, check for and remove the leaked Spark scratch directory (only when no Java process is alive) | done |
| Runbook §1: "log stops with no traceback" → check the kernel log for an OOM kill | done |
| Runbook §0: free disk needed at 3× (measured peak: +29 GB during a full rebuild) | done |
| Keep 64 shuffle partitions (T7) as the setting: it is the one that completed at 1× and at 3× | done (no change) |
| Do **not** raise partitions again at 3× without also giving the process more room outside the heap (a smaller heap, or a larger container). That needs a change to the job launcher, since the heap is fixed when the process starts. Not attempted: at 3× the target is missed by the time the work itself takes, not only by the spill (ADR 0001) | decided |

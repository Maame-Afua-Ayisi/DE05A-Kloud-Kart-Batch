# Postmortem: a full rebuild died mid-write when the disk filled up

- **Date:** 2026-12-13, 18:30–18:41 UTC
- **Severity:** low. Scratch namespace only; no published table affected.
- **Status:** resolved.
- **Type:** real, unplanned incident. This is **not** one of the instructor's drills.
- **Evidence:**
  - `work/evidence/incidents/2026-12-13_disk_full_t5.txt`;
  - `work/evidence/tuning/t5_driver_listing_FAILED_disk_full.{log,md}`;
  - `kk_tune.pipeline_runs`.

## Summary

Tuning experiment T5 started a full rebuild into the scratch namespace `kk_tune`. About 6 minutes in, during the
event-table write, Spark failed with `java.io.IOException: No space left on device`.

The table was not damaged. The Iceberg commit never happened, so `kk_tune.events` stayed on the previous good
snapshot, and readers saw nothing half-written.

The run left two traces:

- a `RUNNING` row in `pipeline_runs` with no end row (the attempt to record `FAILED` also failed, for lack of disk);
- 368 orphan data files.

## Timeline (UTC)

| Time | Event |
|---|---|
| 18:28:18 | T4 rebuild commits `kk_tune.events` snapshot 8625716023895515932: the last good state |
| 18:30:49 | T5 rebuild starts (`rebuild-20261213T183049-afb87b`, RUNNING row written) |
| ~18:37:30 | Task fails: `FSError: No space left on device` while writing data files; job aborts, process exits |
| 18:37 | `tools/tune_run.sh` records `status: failed` (410 s) |
| 18:38 | Operator finds the cause in the log; `df` shows the disk full; `du` shows 16 GB of layout-experiment copies and 12 GB of `kk_tune` snapshots |
| 18:38 | Evidence captured: run row still RUNNING, events still at 18:28 snapshot, 368 new unreferenced files |
| 18:38 | Freed space: purged the layout-experiment copies (results already saved as JSON) and docker build cache |
| 18:39 | Marked the dead run `ABANDONED` (SQL in runbooks/recovery.md §2) |
| 18:39 | `maintenance --orphan-older-than-hours 0.05` **refused by Iceberg** (minimum 24 h) after expiring snapshots |
| 18:40 | `maintenance --skip-orphans --retain-last 1` expired the scratch snapshots; disk 53% → 40% used |
| 18:41 | T5 re-run started |

## Impact

- No published (`kk`) table was touched, and no reader could have seen partial data.
- One tuning measurement was lost and repeated.
- 368 orphan files (part of the 2.4 GB event folder) were left behind. They were harmless, because no snapshot
  referenced them. They were removed later the same day, when the scratch tables of `kk_tune` were dropped with
  `PURGE` after tuning (the `kk_tune` folder is now empty).

## Root cause

**Disk use grew with every experiment, and nothing removed it.**

- Every full rebuild replaces all data files. The old files stay on disk for as long as a snapshot references them.
- Five tuning rebuilds into `kk_tune` therefore kept five copies of the history (12 GB).
- The layout experiment added six more copies (16 GB).
- The shuffle and spill files of a running rebuild need several more GB on top.

The session's disk allowance ran out.

**Why the scratch namespace was not cleaned.** The maintenance job existed, but it was not run between experiments.
Its defaults also keep 10 snapshots for 7 days, which suits production, not a scratch area.

## What went well

- **Atomic commits held.** The failed write left the table exactly as before. No manual repair was needed.
- **The run log told the truth.** A RUNNING row without an end row is the documented sign of a killed run (runbook
  §1). It was recognised in a minute.
- **Iceberg's 24-hour guard on orphan removal stopped an unsafe clean-up.** The guard exists because a running
  write's files look exactly like orphans.

## What went wrong

- No disk-usage check before starting a write-heavy run.
- The maintenance job's own "is anything still running?" check only looked back 6 hours. It would not have helped,
  and it misled the operator into trying a short orphan cut-off.

## Actions

| Action | Status |
|---|---|
| `tools/tune_run.sh` expires scratch snapshots (keep 1) after every experiment | done |
| `maintenance.py` refuses an orphan cut-off under 24 h with a clear explanation, and refuses while a run that started before the cut-off is still RUNNING; `--skip-orphans` added | done |
| Runbook: "how to tell a run finished" covers a RUNNING row whose FAILED write also failed; how to mark it ABANDONED | done (runbooks/recovery.md §1–2) |
| Runbook: check free disk (`df -h`) before a full rebuild; a full rebuild needs about 12 GB free at today's volume (about 2 GB of new data files plus up to 8.5 GB of shuffle files in the largest shuffle, from the stage reports) | done (runbooks/recovery.md §0) |
| Drop experiment tables as soon as their results are saved | practice adopted |

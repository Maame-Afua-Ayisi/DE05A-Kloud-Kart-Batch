# Postmortem (REHEARSAL): a month reprocess killed in the middle of writing

- **Date:** 2026-12-13, 21:26–21:38 UTC
- **Type:** **REHEARSAL** of drill A ("job killed mid-write"), run by me with `tools/drills/drill_a_kill_mid_write.sh`.
  The instructor's unannounced drill did not happen during this work, so this is a rehearsal of the same scenario,
  not a response to it. The same scenario also happened for real at 3× volume (OOM kill; postmortem
  `2026-12-13-oom-kill-3x-tuning.md`).
- **Severity (as if real):** low. No reader saw partial data. Recovery took about 5 minutes.
- **Target:** the published namespace `lake.kk`, month 2025-12 (the largest month: 6,785,351 events).
- **Evidence:** `work/evidence/drills/a_kill_mid_write/`:
  - `state.md`: before and after the kill;
  - `recovery.md`: every runbook step with its output;
  - `rollback_rehearsal.md`: runbook §4 rehearsed;
  - `killed_run.log`.

## What was done

`./kloudkart rebuild --month 2025-12` was started. The script watched the Spark UI until the events overwrite job had
finished at least one write task. Then it killed the Spark driver with `kill -9`: no shutdown hooks, no `finally`
blocks, like a container restart or an out-of-memory kill.

## Timeline (UTC)

| Time | Event |
|---|---|
| 21:26:32 | State captured: `kk.events` at snapshot 8366391012417626834; 6,785,351 events in Dec 2025, all ids unique; 829 data files on disk |
| 21:27:17 | Month reprocess starts (`rebuild-20261213T212717-108a71`, RUNNING row) |
| 21:27:59 | **Driver killed** during the events overwrite job: 1 of 21 write tasks complete |
| 21:28:03 | After: `kk.events` and `kk.order_lines` on the same snapshots as before; Dec 2025 still 6,785,351 events, all unique; **832** data files on disk (3 written and never committed) |
| 21:28:50 | Runbook §1: no Java process; run log shows RUNNING with no end row → killed. Kernel log: no OOM entry for this time → killed from outside |
| 21:29 | §1 step 4: the last commits of events, order lines, promotion table and daily metrics are all from 20:00, before the run started → nothing published by the killed run |
| 21:29:44 | §2 step 2: run marked `ABANDONED` |
| 21:29:56 | §2 step 3: Spark's leaked scratch directory removed (508 MB of shuffle files + 46 MB) |
| 21:30:12 | §2 step 4 / §3: month re-run with `tools/reprocess_and_verify.sh` |
| 21:33:03 | Re-run SUCCEEDED (85.3 s job, 93.8 s wall). Verification: events and order lines for Dec 2025 **identical row for row** to the state before the drill; **0 files of other months changed** (701 event files, 23 order-line files) |
| 21:34–21:38 | Runbook §4 rehearsed on `kk.order_lines`: roll back to the previous snapshot, `./kloudkart summaries`, undo, `./kloudkart summaries` again. Figures unchanged throughout (the two snapshots hold the same data) |

## What happened to the data

- **Nothing a reader could see.** Iceberg publishes a write only when it commits a new snapshot, and the commit is
  the last step. The driver died before it, so the table kept pointing at the previous snapshot. The month's row
  count and uniqueness were checked before and after.
- **3 orphan data files** (from the one finished write task) remain under `kk/events/data`. No snapshot references
  them. They are deleted by the weekly `./kloudkart maintenance` (runbook §6, run by hand) once they are older than its 72-hour cut-off (§2 step 5).
  Iceberg itself refuses a cut-off under 24 hours, because the files of a write still running look the same.
- **One RUNNING row with no end row** in `pipeline_runs`, now followed by an `ABANDONED` row with a note. History is
  appended, never edited.

## What went well

- Atomic commits: no repair of data was needed, only a re-run.
- The runbook's decision table (§1) identified the case at once: RUNNING, no process, no FAILED row.
- The month re-run is idempotent: it replaces exactly the month, and the verifier proves it.
- Total time from kill to verified data: **about 5 minutes**, 1.5 of them the re-run itself.

## What went wrong, or could have

- **Spark's scratch directory leaks on a kill.** Here it was 554 MB. In the real 3× incident it was 21 GB, enough to
  make the next run fail for lack of disk. The runbook step for it was added after that incident and used here.
- **The rollback rehearsal exposed a trap:** after `rollback_to_snapshot`, the newest row in `.snapshots` is *not*
  the live version (a rollback creates no snapshot). The check I first wrote looked at the newest snapshot and
  would have reported the wrong version. The runbook now says to check the `main` branch in `.refs` (§1 step 4, §4).
- **Statement in the runbook was wrong:** it said all tags are kept for 10 years. `last-good` is kept for 90 days.
  Corrected.

## Actions

| Action | Status |
|---|---|
| Runbook §1/§4: identify the live version from `.refs` (`main`), not from the newest snapshot | done |
| Runbook §4: tag retention corrected (`fc-*`/`cr-*` 10 years, `last-good` 90 days); §4 rehearsal linked | done |
| Runbook §2 step 3 (leaked scratch directory) confirmed in practice | done |
| The weekly maintenance run removes the 3 orphan files once they are older than 72 hours | open: due after 2026-12-16 21:28 UTC; not verifiable within this lab |

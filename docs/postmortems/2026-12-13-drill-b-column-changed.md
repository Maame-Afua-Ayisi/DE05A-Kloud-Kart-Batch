# Postmortem (REHEARSAL): a new export arrived with a renamed column

- **Date:** 2026-12-13, 21:38–21:44 UTC
- **Type:** **REHEARSAL** of drill B ("a column changed in a new export"), run with
  `tools/drills/drill_b_column_changed.sh`. The instructor runs the real drill after submission; its postmortem will
  be added then.
- **Severity (as if real):** none for readers: no wrong data was published. It found one real defect, fixed the same
  day.
- **Evidence:** `work/evidence/drills/b_column_changed/`: `run1_state.md`, `run1_run.log` (first rehearsal, found
  the defect); `state.md`, `run.log` (second rehearsal after the fix, plus the footer comparison and the clean-up).

## What was done

The raw exports are evidence and must not be changed, so the drill built its own data root,
`/home/jovyan/data/drill_b`:

- symlinks to the generator's folders, meant to be used read-only (one was not: see the timeline and Contributing
  factors);
- one **new arrival folder**, `clickstream/ingest_date=2026-10-03/` (since 2026-12-14: `2026-10-06`, a name the
  history does not have), holding a copy of a real platform file (`ingest_date=2026-09-30/part-00000.parquet`,
  164,764 rows) with **`event_type` renamed to `event_name`**.

It then ran `./kloudkart rebuild --month 2026-09` against that root. The new folder is inside September's 7-day
late-arrival window, so the month picks it up.

## Timeline (UTC)

| Time | Event |
|---|---|
| 21:38:54 | Rehearsal 1 starts the September reprocess on the drill root |
| 21:38:58 | `kk.products` and `kk.promotions` get **new snapshots** |
| 21:39 | Run stops: `SCHEMA CONTRACT BROKEN for click_platform: … column 'event_type' (string) is missing; new column(s) ['event_name', 'ingest_date'] present - renamed? … Nothing was written.` FAILED row with that error in `pipeline_runs` |
| 21:39 | Check: `kk.events` unchanged. But the two reference tables **were** rewritten (same content) |
| 21:39–21:40 | Code changed so every check runs before any write; drill script corrected; 13 unit tests pass |
| 21:40:33 | Rehearsal 2: same file, now a pure rename |
| 21:41 | Run stops with the same message, now naming only `event_name`. **All tables, reference data included, on their previous snapshots** |
| 21:41 | Runbook §5 step 2: the file's footer compared with a current file: the only difference is `event_type` → `event_name` |
| 21:41:39 | Regression check of the reordered job: Dec 2025 reprocess on the real data, verified identical, no other month's files changed; 98.2 s (1× month spread 94.6–103.3 s) |
| 21:44 | Drill folder removed. **Correction (2026-12-14):** the test file had been written *through a symlink into the generator's folder* `history/clickstream/ingest_date=2026-10-03/`, so removing the drill folder did not remove it. Found and fixed next morning: postmortem `2026-12-14-drill-file-written-into-raw-history.md` |

## Impact on Nana's numbers

- **None. The changed column was caught, not absorbed.** If it had been absorbed, the 164,764 events of that file
  would have had no event type: they would have counted as neither views, cart adds nor purchases, and September's
  funnel figures would have been silently low.
- No event or order data was written in either rehearsal. In rehearsal 1, the reference tables (products,
  promotions) were rewritten with **identical** content before the run stopped, so no figure changed, but the
  message "Nothing was written" was not literally true. Fixed (Actions).

## How it was detected

The schema contract, before any event data was read. It compares every raw file's footer with the expected schema
and stopped the run with a message that names the file, the missing column, the new column and the likely cause
("renamed?"), and points to runbook §5. The run log recorded `FAILED` with the full message.

The defect (reference tables written before the checks) was detected by comparing every table's snapshot before
and after the failed run, as the drill script does.

## What the runbook got right and wrong

**Right:**

- §5's first step, "nothing to roll back", held after the fix: confirmed from the snapshots.
- §5 step 2 (read the named file's footer and compare it with a current file) found the exact change in a minute.
- §5's rule: never loosen the contract, infer the schema or edit the raw file. The response is a decision with the
  producing team, then either a new contract version with an explicit `event_name → event_type` mapping and a unit
  test, or a corrected export.

**Wrong:** nothing in the runbook text. Its promise that a contract failure leaves nothing to roll back was not
fully true of the *code* until the fix below; no text change was needed.

The decision in §5 step 3 (permanent rename or mistake) was not taken, because no rename exists in the real data.
Adding a mapping for a hypothetical change would be an abstraction nobody needs.

## Contributing factors

- **The job wrote before it checked.** The rebuild wrote the reference tables first, and only then listed and
  checked the clickstream files. The orders preflight similarly ran after the events were committed.
- **The drill's own file changed two things, not one.** `pyarrow.parquet.read_table` adds the folder's
  `ingest_date=` value as a column when reading a file inside such a folder. The contract reported it correctly,
  but the drill was meant to change exactly one column.
- **Symlinked folders made "my folder" and "the generator's folder" the same path**, so the drill file landed in the
  raw history (separate postmortem, 2026-12-14).

## Actions

| Action | Status |
|---|---|
| Run every contract and preflight before the first write, so "Nothing was written" is always true | done (`work/pipeline/commands/rebuild.py`), verified by rehearsal 2 and a regression reprocess |
| Drill script reads the file alone (`ParquetFile(...).read()`), so it changes exactly one column | done |
| Drill script uses a folder name the history does not have, refuses to write outside its own root, and refuses to run if the folder exists | done (2026-12-14) |

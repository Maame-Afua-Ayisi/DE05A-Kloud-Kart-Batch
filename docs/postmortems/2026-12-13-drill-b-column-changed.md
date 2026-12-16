# Postmortem (REHEARSAL): a new export arrived with a renamed column

- **Date:** 2026-12-13, 21:38–21:44 UTC
- **Type:** **REHEARSAL** of drill B ("a column changed in a new export"), run by me with
  `tools/drills/drill_b_column_changed.sh`. The instructor's unannounced drill did not happen during this work.
- **Severity (as if real):** none for readers: no bad data was published. It found one real defect, fixed the same
  day.
- **Evidence:** `work/evidence/drills/b_column_changed/`:
  - `run1_state.md`, `run1_run.log`: first rehearsal (found the defect);
  - `state.md`, `run.log`: second rehearsal after the fix, plus the footer comparison and the clean-up.

## How the drill was staged (without touching the raw exports)

The raw exports are evidence and must not be changed. So the drill built its own data root,
`/home/jovyan/data/drill_b`:

- symlinks to the generator's folders, meant to be used read-only (one was not: see the correction in the timeline);
- plus one **new arrival folder**, `clickstream/ingest_date=2026-10-03/` (since 2026-12-14: `2026-10-06`, a name the history does not have), holding a copy of a real platform file
  (`ingest_date=2026-09-30/part-00000.parquet`, 164,764 rows) with **`event_type` renamed to `event_name`**.

It then ran `./kloudkart rebuild --month 2026-09` against that root. The 2026-10-03 folder is inside the 7-day late-arrival
window for September, so the month picks it up.

## Timeline (UTC)

| Time | Event |
|---|---|
| 21:38:54 | Rehearsal 1 starts the September reprocess on the drill root |
| 21:38:58 | `kk.products` and `kk.promotions` get **new snapshots** |
| 21:39 | Run stops: `SCHEMA CONTRACT BROKEN for click_platform: … column 'event_type' (string) is missing; new column(s) ['event_name', 'ingest_date'] present - renamed? … Nothing was written.` FAILED row with that error in `pipeline_runs` |
| 21:39 | Check: `kk.events` unchanged. But the two reference tables **were** rewritten (same content) |
| 21:39–21:40 | Two findings (below). Code changed so every check runs before any write; drill script corrected; 13 unit tests pass |
| 21:40:33 | Rehearsal 2: same file, now a pure rename |
| 21:41 | Run stops with the same message, now naming only `event_name`. **All tables, reference data included, on their previous snapshots** |
| 21:41 | Runbook §5 step 2: the file's footer, compared with a current file: the only difference is `event_type` → `event_name` |
| 21:41:39 | Regression check of the reordered job: Dec 2025 reprocess on the real data, verified identical, no other month's files changed; 98.2 s (1× month spread 94.6–103.3 s) |
| 21:44 | Drill folder removed. **Correction (2026-12-14):** the test file had in fact been written *through a symlink into the generator's folder* `history/clickstream/ingest_date=2026-10-03/`, so removing the drill folder did not remove it, and the "9,258 files before and after" count taken here already included it. Found and fixed next morning: postmortem `2026-12-14-drill-file-written-into-raw-history.md` |

## What the drill found

1. **The contract did its job.**
   - It stopped the run before any event data was read: the check uses file footers.
   - The message named the file, the missing column, the new column and the likely cause ("renamed?"), and pointed
     to the runbook.
   - The run log recorded FAILED with the full message.
2. **Defect: "Nothing was written" was not literally true.**
   - The rebuild wrote the reference tables (products, promotions) first, and only then listed and checked the
     clickstream files.
   - The content written was identical, so no figure changed. But the message promises something the code did not
     guarantee.
   - The same flaw affected the orders preflight: it ran after the events had been committed, while saying
     "nothing was written".
   - **Fix** (`work/pipeline/commands/rebuild.py`): all schema contracts (events and orders) and both preflights now run before the
     first write of any table. Proven by rehearsal 2 (no snapshot moved) and by the Dec 2025 regression check.
3. **Flaw in the drill itself.** My first drill file also gained an `ingest_date` column.
   - `pyarrow.parquet.read_table` adds the folder's `ingest_date=` value as a column when reading a file inside such
     a folder.
   - The contract reported it correctly, but the drill was meant to change exactly one thing.
   - The script now reads the file alone (`ParquetFile(...).read()`).

## What a real response would be (runbook §5)

1. Nothing to roll back: confirmed by snapshots.
2. Read the footer of the named file (done; a pure rename).
3. Ask the producing team whether `event_name` is a permanent rename or a mistake. **The decision belongs to them and
   us together, and was not taken in the rehearsal.**
   - If permanent: add a new contract version for the platform clickstream with a mapping
     `event_name → event_type`, plus a unit test with a tiny file in the new shape, then re-run the month.
   - If a mistake: wait for a corrected export.
4. Never loosen the contract, infer the schema, or edit the file.

Nothing was implemented for step 3, because no rename actually exists in the data. Adding a mapping for a
hypothetical change would be the kind of unneeded abstraction the brief warns against.

## Actions

| Action | Status |
|---|---|
| Run every contract and preflight before the first write, so "Nothing was written" is always true | done (`rebuild.py`), verified by rehearsal 2 and a regression reprocess |
| Drill script builds a pure single-column change | done |
| Runbook §5 statement "Nothing to roll back" now holds for contract *and* preflight failures | holds after the fix; no text change needed |

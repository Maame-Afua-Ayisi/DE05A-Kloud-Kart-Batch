# ADR 0006: Applying the two mid-lab change requests to the existing tables

- **Status:** Accepted and applied (2026-12-13, run `change_requests-20261213T165527-c18c1b`)
- **Evidence:**
  - `work/evidence/change_requests/change_requests-20261213T165527-c18c1b.json`;
  - `work/evidence/change_requests/mixed_spec_after_sep_reprocess.txt`;
  - `work/evidence/maintenance/*.json`;
  - layout measurements in ADR 0002;
  - git history: the commit before `Change requests applied` holds the state before the change requests.

## Context

Two requests arrived after the curated tables held two years of history.

- **CR-1, Finance:** every corrected line must say why it was corrected.
- **CR-2, Adwoa:** her queries now mostly cover the last 90 days, by day and by category.

Both had to be applied to the existing tables **without rewriting history**. Old snapshots must stay readable as they
were, and old data files must not be rewritten just to change a definition.

## Decision

Both changes are **idempotent migrations** in `work/pipeline/kloudkart/publish/tables.py`: `NEW_COLUMNS` and `PARTITION_EVOLUTION`.

- Every job runs them after `CREATE TABLE IF NOT EXISTS`, so a brand-new lake and the evolved lake end up identical.
- `./kloudkart change-requests` applied them once to the live tables, with before/after evidence and checks.

**CR-1: add `correction_reason` to `order_lines`.**

- Done with `ALTER TABLE … ADD COLUMN correction_reason string AFTER correction_raised_on`. This is a metadata-only
  change.
- The reason is filled from `kk.finance_corrections.reason` in three places: the corrections MERGE, every rebuild
  (curate joins it), and a one-time back-fill MERGE for the 1,884 lines already corrected.
- Rebuilds stop if a corrected line has no reason.

**CR-2: events change partitioning, from `months(event_ts)` to `days(event_ts)`.**

- Done with `ALTER TABLE … REPLACE PARTITION FIELD months(event_ts) WITH days(event_ts)`.
- This is partition *evolution*: existing files keep their monthly layout, and only new writes use days.
- Why days and not days + category is measured in ADR 0002.
- `order_lines` is deliberately **not** re-partitioned, again from ADR 0002: daily files of 150 KB, no gain on her
  query.
- Adwoa's "by category" need is met by `kk.daily_category_metrics`, the improvement (`improvement.md`). One day by
  category per row makes her queries read kilobytes.

**Optional: rewrite only the hot 90 days into the new layout.** This was done once with
`./kloudkart maintenance --tables events --where "event_ts >= TIMESTAMP '2026-07-01 00:00:00'" --rewrite-all`.

## What the checks showed (from the evidence file)

| Check | Result |
|---|---|
| events: snapshot id before = after the ALTER | true; no new snapshot, no data written |
| events: data files before = after | 35 = 35, identical paths |
| order_lines: files rewritten by the back-fill | 1 of 24 (March 2026 partition, 5.26 MB); 23 untouched |
| back-fill commit | 1,884 rows updated, 231,969 copied within that one file, 0 inserted or deleted |
| corrected lines without a reason / reasons without a correction | 0 / 0 |
| any other column changed on any line | 0 rows (EXCEPT ALL in both directions against tag `cr-2026-12-before`) |
| time travel to `cr-2026-12-before` | reads with the **old** schema (no `correction_reason` column) |
| query across the old and new layout | 90-day event count 16,035,231 before and after; Iceberg plans both specs together |
| reprocess of 2026-09 after CR-2 | 30 daily files (spec 1) beside 34 monthly files (spec 0); month identical to before |
| hot-90-day rewrite | 93 daily files for 1 Jul – 1 Oct 2026; row count unchanged |

## What went wrong, and what changed because of it

**What happened.**

- The first general `./kloudkart maintenance` run after CR-2 compacted with no row filter.
- Iceberg's `rewrite_data_files` treats every file written under an **older partition spec** as a rewrite candidate.
- So it rewrote all 31 remaining monthly event files (1.65 GB) into 639 daily files. That run took 211 s for all
  tables, and it silently did the history rewrite the change request said to avoid.

**What it did and did not change.**

- The data did not change: 107,493,893 rows, all ids unique.
- The CR itself had already been applied and verified without a rewrite.
- The table simply reached the layout the next full rebuild would produce anyway.

**What we changed.** Maintenance now compacts only the last 35 days (`--since-days`) of time-partitioned tables. A
wider rewrite must be asked for explicitly with `--where`. A second run confirmed nothing else was touched: 732 → 732
files.

## Consequences

- Old snapshots remain readable with their own schema and layout. Tags `cr-2026-12-before/-after` pin them for 10
  years.
- The pinned old files cost disk: about 1.9 GB of monthly files are retained by the `before` tag. Dropping the tag
  after Finance and Adwoa sign off releases them at the next expiry.
- **Cost if wrong:**
  - A column added in the wrong place or with the wrong type can be dropped or renamed with ALTER. Old snapshots are
    unaffected.
  - If daily partitions prove wrong, the spec can evolve again with no rewrite.

# ADR-003: Resolve duplicates by key, apply Finance's corrections beside the exported values, and publish only after an audit

- **Status:** Accepted
- **Date:** 2026-12-13 (correction reasons added by Finance's change request CR-1 on 2026-12-13; write-audit-publish
  added 2026-12-14)
- **Decision owner:** Maame Ayisi, data engineer (Lab 05A, cohort_1)

## Context

Three different things look like "the same row twice". Treated the same way, they give wrong numbers:

1. **Re-sent events.** `ingest_date=2026-02-16/part-00001-resend.parquet` repeats 429,495 events from 9–13 Feb 2026.
   Every copy is identical to its original in every column (0 differ).
2. **Re-exported order lines.** 220,811 November 2025 lines appear in the 2025-12-02 export and again in the
   2026-01-05 re-export. In 31,012 the status changed, always from `pending` to final; nothing else changed. The
   later copy is the truth, not a duplicate to drop at random.
3. **Finance's corrections.** 1,891 rows: 1,884 give the discount the app failed to record on flash sale FS2603A
   (17 Mar 2026); 2 exactly repeat another row; 5 refer to order ids that do not exist. The list arrives after the
   orders, and must change revenue without losing what the order system said.

Then the requirements moved: Finance's CR-1 asks that **every corrected line says why it was corrected**, on the
existing table, without rewriting history.

Finally, every rule above must never be half-applied in front of readers. Before 2026-12-14 the pipeline protected
readers with a separate *preflight* pass over the raw exports (100–138 s of a 520–630 s rebuild at 1×), and a job
killed between the event write and the order-line write could still leave new events beside old order lines.

## Decision

We keep one row per key with a deterministic rule (events by `event_id`; order lines by `(order_id, line_no)`,
latest export wins), load every Finance row with an outcome and apply only valid ones into an effective discount and
a reason beside the exported discount, and stage every fact write on an Iceberg branch that becomes visible only
after an audit passes.

The rules in full:

| Case | Key | Rule | Recorded where |
|---|---|---|---|
| Re-sent events | `event_id` | One row per id; prefer a file that is not a re-send, then the lowest file name, so a rerun picks the same row | `duplicates_removed` in `kk.reconciliation`; the kept row's `source_file` |
| Re-exported lines | `(order_id, line_no)` | Latest export by `exported_at`, then `export_date`, then file name | `superseded_copies` on the kept line; `superseded_removed` in reconciliation |
| Finance rows | `(order_id, line_no)` | Every row into `kk.finance_corrections` with an outcome, checked in order: `invalid`, `conflicting_amount`, `duplicate_row`, `no_such_order_line`, `applied`. Only `applied` rows change a line | outcome counts in reconciliation; tags `fc-<date>-before/-after` on `order_lines` and `promo_performance` |

- An applied correction sets `discount_ghs`, `net_revenue_ghs`, `correction_raised_on` and (CR-1)
  `correction_reason`, and never touches `discount_exported_ghs`.
- Corrections are applied by a `MERGE` when a list arrives (`./kloudkart corrections`) and inline by every rebuild
  from `kk.finance_corrections`, so a rebuild cannot forget one.
- CR-1 is an idempotent migration in `work/pipeline/kloudkart/publish/tables.py` (`NEW_COLUMNS`):
  `ALTER TABLE … ADD COLUMN correction_reason`, metadata only, plus one back-fill `MERGE` for the 1,884 lines
  already corrected. A rebuild stops if a corrected line has no reason.
- Write-audit-publish: `events` and `order_lines` are written to branch `audit_<run id>`. The audit uses counters
  gathered during the write, one per-file query on the branch (price unit per arrival folder, late-arrival window)
  and the reconciliation. Only if all pass are `products` and `promotions` replaced and `main` fast-forwarded to the
  branch. On failure the branch is kept for inspection (`docs/runbooks/recovery.md` §7).

## Alternatives considered

### Alternative A: `dropDuplicates()` on all columns for events

- **How it would work:** Spark's whole-row de-duplication.
- **Why it is attractive:** One line of code; the same result today, because the copies are identical.
- **Why rejected:** It hides the case where a re-send differs (two "versions" of one event would both survive) and
  shuffles every column. A key plus a deterministic order does neither.

### Alternative B: Keep the first export of an order line

- **How it would work:** The earliest copy wins.
- **Why it is attractive:** The first export is what was reported at the time.
- **Why rejected:** 31,012 lines stay stuck at `pending`, of which 13,212 were later cancelled and 7,665 returned,
  so Black Friday 2025 revenue would be overstated.

### Alternative C: Overwrite the discount in place, or edit the raw files

- **How it would work:** Replace `discount_ghs` with Finance's figure, or patch the exports.
- **Why it is attractive:** Simplest; one column to read.
- **Why rejected:** Editing raw exports is forbidden (they are evidence). Overwriting without the exported value
  leaves Finance and an auditor unable to see what changed. Keeping both, plus a reason, costs one column.

### Alternative D: Keep the preflight scan, or write to `main` and roll back on failure

- **How it would work:** Check the raw data before writing (the old way), or write first and undo bad runs.
- **Why it is attractive:** The preflight was already built and tuned; roll-back needs no branches.
- **Why rejected:** The preflight reads every raw file a second time and still left a window where a killed run
  mixed new events with old order lines. Roll-back lets readers see unaudited rows until the undo. Iceberg's
  `spark.wap.id` staging would also work, but a named branch can be queried while investigating, and
  `fast_forward` refuses if someone else wrote meanwhile.

## Consequences

- **What this buys:** Every raw row is accounted for (events: raw = curated + duplicates; lines: raw = curated +
  superseded), and the run stops if either does not balance. Finance's before/after is one time-travel query.
  Readers never see a half-written or unaudited result. Faster runs: full rebuild 617.0 → 492.2 s, month
  82.4 → 72.9 s at 1× and 169.7 → 136.4 s at 3× (back-to-back A/Bs, `work/evidence/wap/ab/`).
- **What this costs:** Four short commits at publish time instead of two writes; a run killed inside those seconds
  can still mix runs, and re-running the scope fixes it. Failed audits leave branches that pin files until dropped.
  The audit checks published rows only (after de-duplication), not superseded copies that are never published.
- **What it costs the client if I am wrong:** If a later export were ever worse than an earlier one (a buggy
  re-export), "latest wins" would publish the worse value, and the reconciliation would not notice because counts
  still balance. The value checks in the audit and the time-travel tags are the guard and the way back.
- **What would make me revisit this:** The diagnosis reporting a re-send that differs from its original
  (`dup_non_identical`, 0 today); a correction list with `conflicting_amount` rows (nothing is applied until a
  person decides); Finance adopting a reason vocabulary that should be validated.

## What this survives

- **The 5 unmatched and 2 repeated Finance rows:** loaded with outcomes `no_such_order_line` and `duplicate_row`,
  not applied, and listed for Finance (`docs/data_findings.md` F-14).
- **CR-1 on the live table:** 1 of 24 order-line files rewritten (March 2026), 1,884 rows updated, 0 inserted or
  deleted, 0 corrected lines without a reason, 0 other columns changed (EXCEPT ALL against tag
  `cr-2026-12-before`); time travel to that tag reads the old schema without the column.
- **A job killed mid-write:** killing a real full run before publish left `main` untouched
  (`work/evidence/wap/killed_before_publish.md`; drill rehearsal in
  `docs/postmortems/2026-12-13-drill-a-job-killed-mid-write.md`).
- **A month reprocess:** reprocessing 2025-11, 2026-03, 2026-04 and 2026-09 left every row identical to the full
  rebuild (`work/evidence/month_reprocess/`).

# ADR 0003: Duplicates, re-exports and Finance corrections

- **Status:** Accepted (2026-12-13)
- **Deciders:** Data engineering (Lab 05A, cohort_1)
- **Evidence:** `work/evidence/diagnosis/history.json`, `work/evidence/runs/`, `kk.reconciliation`,
  `kk.finance_corrections`, `data_findings.md` F2, F3, F6

## Context

Three different things look like "the same row twice". If they are treated the same way, the numbers come out wrong.

1. **Re-sent clickstream events.** `ingest_date=2026-02-16/part-00001-resend.parquet` repeats 429,495 events that had
   already arrived (event dates 9–13 Feb 2026). Every copy is byte-for-byte identical to its original: the check
   over all columns found 0 that were not.
2. **Re-exported order lines.** 220,811 November-2025 order lines appear in both the 2025-12-02 export and the
   2026-01-05 re-export. In 31,012 of them the status changed, always from `pending` to a final status. No other
   column changed. The later copy is the truth, not a duplicate to discard at random.
3. **Finance corrections.** `corrections/finance_corrections.csv` has 1,891 rows:
   - 1,884 give the discount that the app failed to record on flash sale FS2603A (17 Mar 2026);
   - 2 are exact repeats of another row;
   - 5 refer to order ids that do not exist (`KK-9xxxxxxx`, "customer complaint refund").

   Finance's list arrives later than the orders. It must change revenue without losing what the order system
   originally said.

## Decision

| Case | Key | Rule | Recorded where |
|---|---|---|---|
| Re-sent events | `event_id` | Keep one row per id. Prefer a file that is not a re-send, then the lowest file name, so a rerun picks the same row | `duplicates_removed` in `kk.reconciliation`; the kept row's `source_file` |
| Re-exported lines | `(order_id, line_no)` | Keep the latest export: by `exported_at`, then `export_date`, then file name | `superseded_copies` on the kept line; `superseded_removed` in reconciliation |
| Finance corrections | `(order_id, line_no)` | Load every row into `kk.finance_corrections` with an `outcome`. Apply only `applied` rows | outcome counts in reconciliation; tags `fc-<date>-before/-after` |

Correction outcomes are checked in this order:

1. `invalid`: missing field, negative amount, or an amount larger than the line's gross;
2. `conflicting_amount`: the same line has two different amounts (nothing is applied; a person must decide);
3. `duplicate_row`;
4. `no_such_order_line`;
5. `applied`.

Applying a correction:

- sets `discount_ghs` (the effective discount), `net_revenue_ghs`, `correction_raised_on` and, since change
  request CR-1, `correction_reason`;
- never touches `discount_exported_ghs`, which keeps what the order system exported.

The correction is applied in two places:

- by an Iceberg `MERGE` when a new list arrives (`./kloudkart corrections`);
- inline by every rebuild, from `kk.finance_corrections`, so a rebuild cannot "forget" a correction.

Before and after each list, the job tags `order_lines` and `promo_performance`, so the effect can be shown with
time travel.

Nothing is deleted outside the curated tables. The raw exports are never modified.

## Alternatives considered

- **`dropDuplicates()` on all columns for events.** It gives the same result today, because the copies are
  identical. It hides the case where a re-send differs, and it shuffles every column. Rejected in favour of a key
  plus a deterministic order.
- **Keep the first export of an order line.** That keeps 31,012 lines stuck at `pending`, 7,665 of which were
  later returned and 13,212 cancelled. Rejected.
- **Edit the raw CSV or exports to apply corrections.** This is forbidden: the raw exports are evidence.
- **Overwrite `discount_ghs` without keeping the exported value.** Finance could no longer see what was corrected.
  Rejected.

## Consequences

- Every raw row is accounted for: raw = curated + duplicates (events), and raw = curated + superseded (lines). The
  rebuild stops if either does not balance.
- A future re-send that **differs** from its original keeps exactly one copy, chosen deterministically. The
  diagnosis job reports `dup_non_identical`, which was 0 here; if that ever becomes non-zero, the rule must be
  revisited.
- Latest export wins, so a line whose status is still `pending` remains pending until a later export arrives.
  Revenue on pending lines is counted, and the amount is reported as "at risk" (data_findings F6).
- **Cost if wrong:**
  - If a later export were ever *worse* than an earlier one, for example a buggy re-export, we would publish the
    worse value. Time travel and the tags allow a rollback.
  - The two reconciliation checks would not catch this, because the counts still balance. The preflight value
    checks (price ratio, status vocabulary) are the guard.

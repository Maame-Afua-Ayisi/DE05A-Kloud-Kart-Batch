# ADR 0007: Write, audit, then publish (no separate preflight scan)

- **Status:** Accepted and in use (2026-12-14, commits 6017073, 1489cab and e68783c)
- **Code:** `work/pipeline/commands/rebuild.py` (`rebuild`, `staged_write`, `audit`, `publish`); `work/pipeline/kloudkart/clean/curate.py`
  (audit section)
- **Tests:** `test_rebuild_publishes_only_after_the_audit_passes`,
  `test_unmapped_event_type_is_explained_and_nothing_published`,
  `test_late_arrival_fails_the_audit_and_nothing_published`, `test_unknown_product_fails_the_audit`,
  `test_arrival_window_rule_same_in_python_and_spark`
- **Evidence:**
  - A/Bs, old and new code alternately, back to back: `work/evidence/wap/ab/` (`tools/ab_wap.sh`);
  - identical output: `work/evidence/wap/full_identical_to_pre_wap.json`,
    `work/evidence/wap/verify_3x_month_wap_vs_pre_wap.json`, `work/evidence/month_reprocess/rebuild_wap_check.log`;
  - kill before publish: `work/evidence/wap/killed_before_publish.md`;
  - timing sets: `work/evidence/final/full_wap2_*`, `month_2025-12_wap_*`,
    `work/evidence/volume_3x/spark_month_2025-12_3x_wap_restart.*`

## Context

Before this change, every rebuild read the raw exports **twice**:

1. a *preflight* pass, checking values (vocabulary, keys, unknown products, the late-arrival window, the price unit per
   arrival folder) so that nothing was written if the data was wrong;
2. the curation pass that de-duplicates and writes.

The preflight was the largest single stage of the full rebuild (100–138 s of about 520–630 s at 1×, 307 s at 3×). It
existed only so that bad rows never reached the tables people read. Iceberg branches give the same guarantee
without the extra read: write somewhere readers do not look, check, then make it visible.

## Decision

`events` and `order_lines` are written to a branch `audit_<run id>`, created from `main` at the start of the write
phase. Readers of the table (Nana's report, Adwoa's queries, the summaries) only ever read `main`.

- **Audit, on what was written:**
  - counters collected *during* the write by Spark Observations, null checks only (unknown product; for order lines
    also customer, status, channel, amounts);
  - one small query on the branch, grouped by file (and event month): the mean price / list price per arrival
    folder (the 100× cedis/pesewas check) and the late-arrival window;
  - unmapped event types and missing keys cannot be written at all: the columns are `NOT NULL`, so the write fails;
  - the reconciliation, which before ran after the tables were already replaced, now also runs before publishing.
- **Publish** only if all of it passes: replace `products` and `promotions`, then `fast_forward` `main` of each
  staged table to the branch and drop the branch. `fast_forward` refuses if `main` moved meanwhile.
- **On failure** nothing is published. The branch is kept so a person can see exactly what would have been
  published (runbook §7). If the write itself failed, the old per-folder preflight runs over the raw rows only to
  name the folders in the error message.

## Consequences

- **Speed**, measured as A/Bs, medians of 3 pairs (runtime report §3, §6):

  | Job | Old code (preflight) | Write-audit-publish |
  |---|---|---|
  | Full rebuild, 1× | 617.0 s | **492.2 s** (−20%) |
  | Month 2025-12, 1× | 82.4 s | **72.9 s** (−12%) |
  | Month 2025-12, 3× | 169.7 s | **136.4 s** (−20%); 138.7 s straight after a container restart |

  With this change the 3× month holds the 3-minute target with about 40 s of margin. The 3× full rebuild was not
  re-measured at first (disk); on 12-15, after expiring benchmark snapshots, it took 1,668.1 s cold (1,762 s
  before): still over 20 minutes. Less gained than at 1×, because the raw scan now pays the first read of the raw
  files that the preflight used to pay (runtime report §6.3).
- **The audit's own cost** is one query of about 18 s per full rebuild at 1×. Two first attempts were slower, and
  the stage reports showed why: per-row regular expressions inside the write (+40 s), then an extra Observation in
  the de-duplication stage (7–24 s). Both checks now run per file on the branch.
- **Safety improved in two ways:**
  - a run that fails or is killed before publishing leaves `main` untouched, where before a run killed between
    tables could leave new events with old order lines (checked by killing a real full run, `work/evidence/wap/`);
  - a failed reconciliation now publishes nothing.
- **What the audit covers changed slightly**, deliberately:
  - It checks the rows that will be published: after de-duplication and, for a month run, only the month. The old
    preflight also checked superseded order exports and re-sent duplicate events, which are never published, and
    order lines from other months in the exports a month run lists.
  - Means are over curated rows instead of raw rows. For the price-unit check that changes nothing that matters: a
    unit mix-up moves a folder's mean by 100×.
- **Cost:**
  - a more complex commit path: four short commits at publish time instead of two writes. A run that dies inside
    those seconds can still mix runs, as before; re-running the scope fixes it;
  - failed audits leave branches that pin data files until someone drops them (runbook §7).
- **The partial promotion refresh still works:** after `fast_forward`, `main`'s parent is the previous `main`, so
  its "exactly one commit since the last refresh" check holds (verified on 2025-12).

## Alternatives considered

- **Keep the preflight, make it cheaper.** It was already tuned (T3). It still reads every raw file once more.
- **Iceberg WAP by `spark.wap.id` (staged snapshots, then cherry-pick).** It does the same thing, but a branch has
  a name you can query while you investigate, and `fast_forward` checks that nobody else wrote meanwhile.
- **Write to `main`, roll back on a failed audit.** Readers could see unaudited rows between the write and the
  rollback. Rejected.

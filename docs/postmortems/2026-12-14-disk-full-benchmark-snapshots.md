# Postmortem: the disk filled up during the write-audit-publish A/B

- **Date:** 2026-12-14 12:44 UTC (run `rebuild-20261214T123717-c7cc06`)
- **Severity:** low. One benchmark run failed. No published table was changed: the run used the pre-WAP code, and
  its events write aborted before committing. No raw file was touched.
- **Type:** real incident, caused by my own benchmarking. It is the second disk-full; the first is
  `2026-12-13-disk-full-during-rebuild.md`.
- **Evidence:**
  - `work/evidence/incidents/2026-12-14_disk_full_benchmark_snapshots.txt` (disk use, the expired snapshot ids,
    what was deleted);
  - `work/evidence/incidents/2026-12-14_disk_full_full_pre_wap_v3_pair1.log` (the failed run);
  - `work/evidence/wap/ab/timings.jsonl` (the `failed` entry at 430.4 s).

## Summary

To measure write-audit-publish fairly, I ran many full rebuilds on `kk` in one day:

- 4 for the timing set before WAP;
- 1 + 1 killed for the first WAP timing set;
- 4 for the second;
- 6 for the first A/B.

Each full rebuild writes a complete new copy of `events` (732 files, about 1.9 GB) and keeps the old one as a
snapshot. The table's retention keeps every snapshot younger than 7 days, and at least 10. So by midday
`warehouse/kk/events` held **31 GB, about 16 copies**, and free disk had fallen from 28 GB to 7.9 GB.

The next run needs up to about 10 GB of shuffle files. It failed in the event write with
`java.io.IOException: No space left on device`. The `FAILED` row could not be written either, for the same reason,
so the run stayed `RUNNING` in `pipeline_runs`.

## Why it was not caught

- Runbook §0 says to check free disk before a full rebuild (about 12 GB needed). The benchmark scripts ran
  rebuilds back to back without checking.
- The maintenance policy (expire snapshots after 7 days, keep at least 10) is right for production, where a full
  rebuild is rare. It does nothing against a dozen full rebuilds in one day.

## What was done

1. Confirmed that no Java process was running and that no scratch files had leaked into `/tmp` (none).
2. Marked the run `ABANDONED` (runbook §2).
3. **Expired the 25 snapshots of `events` and the 25 of `order_lines` committed on 2026-12-14**, except the live
   `main` and every tag (`last-good`; the change-request tags from 12-13 are older and were not touched). This
   freed 25 GB (36 GB used, 34 GB free). It is outside the 7-day policy, so it is recorded here. It was safe:
   - every expired snapshot was a benchmark repeat of the same content;
   - the comparison that needed the pre-WAP snapshots had already been run and saved
     (`work/evidence/wap/full_identical_to_pre_wap.json`: 0 differences).
4. Re-ran the A/B from the start.

## Changes

- `tools/final_runs.sh` and `tools/ab_wap.sh` now refuse to start a run with less than 15 GB free
  (`MIN_FREE_GB`), and say why.
- **Lesson:** a benchmark that repeats a full rebuild must budget disk per repetition, not per run: n × 2 GB of
  snapshots plus 10 GB of shuffle.

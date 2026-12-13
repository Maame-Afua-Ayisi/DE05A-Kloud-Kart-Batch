# Progress tracker: Lab 05A (cohort_1)

Status: ✅ done · 🔄 in progress · ⏳ not started · ⚠️ done with a caveat

| # | Work item | Status | Evidence / notes |
|---|---|---|---|
| 1 | Review learning path, brief, rubric, resources | ✅ | `templates.md` not in the provided materials (README, "known gaps") |
| 2 | Environment: pinned limits, history server, `.env` uncommitted | ⚠️ | Pinned image unreachable (quay.io blocked); equivalent image built, same limits verified |
| 3 | Generate history (scale 1.0) + extra scales for baseline and 3× | ✅ | `work/evidence/generation/`. The generator's maximum scale is 2.0, so 3× = history + scale 2.0 stacked |
| 4 | Diagnose every raw row | ✅ | `work/evidence/diagnosis/history.json` |
| 5 | `data_findings.md`: ranked findings, impact, reconciliation, decoys | ✅ | Impact waterfall validated against the analyst's own CSV |
| 6 | Pandas baseline: failure, peak memory, largest surviving scale | ✅ | `work/evidence/baseline/` |
| 7 | Single-machine alternative, actually run | ✅ | `work/alternative/`; identical results for all 74 promotions |
| 8 | Spark + Iceberg pipeline: full, month, promo table, corrections | ✅ | `./kk …`; 13 unit tests |
| 9 | Month reprocess verified identical, nothing else touched | ✅ | `work/evidence/month_reprocess/` (4 months) |
| 10 | Change requests CR-1 (reason) and CR-2 (partition evolution), no history rewrite | ✅ | ADR 0006; one maintenance mistake documented there |
| 11 | Layout experiments (partitioning, codec, small files, compaction) | ✅ | ADR 0002, `work/evidence/layout/` |
| 12 | Tuning loop, one change at a time, with stage reports | ✅ | `work/evidence/tuning/` (T0–T7, including failed attempts) |
| 13 | Final measurements: full and month, 1 cold + 3 warm | ✅ | `work/evidence/final/`: full 593 s median warm, month 95.9 s |
| 14 | 3× volume: Spark and the single-machine alternative | 🔄 | Spark 1,762 s (misses 20 min); alternative OOM at 2 GiB, ok at 6 GiB (158 s), 0 differences; tuning run T8 in progress |
| 15 | Skew evidence and ADR 0004 | ⏳ | `work/experiments/skew.py` |
| 16 | Maintenance job run, with before/after effect | ✅ | `work/evidence/maintenance/` |
| 17 | Drill rehearsals (killed write; changed column) + postmortems | ⏳ | A real disk-full incident already has a postmortem |
| 18 | ADRs 0001–0006 | 🔄 | 0002, 0003, 0005, 0006 written; 0001 drafted (3× parts pending) |
| 19 | `runtime_report.md` | 🔄 | §0–§5 done; §6 (3×) and §7 pending |
| 20 | Memo to Nana | ✅ | `memo_to_nana.md` |
| 21 | Improvement beyond the brief | ⏳ | `kk.daily_category_metrics`; query speed-up to be measured |
| 22 | Runbook | ✅ | `runbooks/recovery.md` (to be re-checked against the drills) |

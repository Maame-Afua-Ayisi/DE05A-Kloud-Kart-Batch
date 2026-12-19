# Local generation check (2026-12-15, Windows host, Docker Desktop, official quay.io image)

The 1× (`history`, scale 1.0) and `scale_2.0` data were generated on this machine before this check, by the user,
with the provided `generate_history.py --cohort cohort_1`. **The generator's console output was not saved**, so the
per-month "events so far" lines cannot be compared and are not reproduced here.

Instead, the files on disk were counted from their Parquet footers (`tools/count_generated.py`, read-only):
`footer_counts.jsonl`. "Generator events" = clickstream rows minus the re-send file, which is what the generator's
final `events so far` line counts.

| | Cloud log (`work/evidence/generation/`) | Local files | Match |
|---|---|---|---|
| history: generator events | 107,493,893 | 107,493,893 | ✅ exact |
| history: Parquet files, size | 9,255 files, 2.16 GB | 9,255 files, 2,156,846,332 B (2.16 GB) | ✅ |
| scale_2.0: generator events | 215,138,822 | 215,138,822 | ✅ exact |
| scale_2.0: Parquet files, size | 9,279 files, 4.13 GB | 9,279 files, 4,132,917,518 B (4.13 GB) | ✅ |

Also from the footers: history has 107,923,388 raw clickstream rows (429,495 in the one re-send file) and 5,310,290
raw order lines, as in `data_findings.md`. 3× raw events = 107,923,388 + 216,001,964 = 323,925,352, as in the cloud
3× rebuild.

Not verified: that the files are byte-identical to the cloud run's (no checksums were kept there).

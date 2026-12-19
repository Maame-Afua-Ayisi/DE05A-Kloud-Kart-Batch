## BEFORE
|t         |snapshot_id        |committed_at           |
|events    |6567572625345566355|2026-12-13 21:42:25.14 |
|products  |3527529157851390949|2026-12-13 21:41:59.483|
|promotions|8301396336077403333|2026-12-13 21:41:59.746|
run: FAILED (exit 1)
[run] rebuild-20261214T074636-583918 FAILED: ContractViolation: SCHEMA CONTRACT BROKEN for click_platform: 1 problem(s) in 1 file(s). Nothing was written.
  /home/jovyan/data/drill_b/clickstream/ingest_date=2026-10-06/part-00000-v2.parquet: column 'event_type' (string) is missing; new column(s) ['event_name'] present - renamed?
Fix: confirm the change with the exporting team, then add a new contract version and a mapping in kk/sources.py (see runbooks/recovery.md#schema-change).
Traceback (most recent call last):
  File "/home/jovyan/work/jobs/rebuild.py", line 164, in <module>
    main()
  File "/home/jovyan/work/jobs/rebuild.py", line 78, in main
    raw_e, fam_e = sources.read_events(spark, root, month, s.late_days)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jovyan/work/jobs/kk/sources.py", line 141, in read_events
    df, f = _read_events_one(spark, r, month, late_days)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jovyan/work/jobs/kk/sources.py", line 153, in _read_events_one
--
    raise ContractViolation(
kk.contracts.ContractViolation: SCHEMA CONTRACT BROKEN for click_platform: 1 problem(s) in 1 file(s). Nothing was written.
  /home/jovyan/data/drill_b/clickstream/ingest_date=2026-10-06/part-00000-v2.parquet: column 'event_type' (string) is missing; new column(s) ['event_name'] present - renamed?
Fix: confirm the change with the exporting team, then add a new contract version and a mapping in kk/sources.py (see runbooks/recovery.md#schema-change).
## AFTER
|t         |snapshot_id        |committed_at           |
|events    |6567572625345566355|2026-12-13 21:42:25.14 |
|products  |3527529157851390949|2026-12-13 21:41:59.483|
|promotions|8301396336077403333|2026-12-13 21:41:59.746|
|run_id                        |status |err                                                                                                                                                                                                                                                                                                           |
|rebuild-20261214T074636-583918|RUNNING|NULL                                                                                                                                                                                                                                                                                                          |
|rebuild-20261214T074636-583918|FAILED |ContractViolation: SCHEMA CONTRACT BROKEN for click_platform: 1 problem(s) in 1 file(s). Nothing was written.\n  /home/jovyan/data/drill_b/clickstream/ingest_date=2026-10-06/part-00000-v2.parquet: column 'event_type' (string) is missing; new column(s) ['event_name'] present - renamed?\nFix: confirm th|

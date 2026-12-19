## BEFORE
|t         |snapshot_id        |committed_at           |
|events    |5895054499131025642|2026-12-13 21:31:18.571|
|products  |1671474511848601562|2026-12-13 21:30:41.123|
|promotions|5635659501317972283|2026-12-13 21:30:41.713|
run: FAILED (exit 1)
[run] rebuild-20261213T213854-b642dc FAILED: ContractViolation: SCHEMA CONTRACT BROKEN for click_platform: 1 problem(s) in 1 file(s). Nothing was written.
  /home/jovyan/data/drill_b/clickstream/ingest_date=2026-10-03/part-00000-v2.parquet: column 'event_type' (string) is missing; new column(s) ['event_name', 'ingest_date'] present - renamed?
Fix: confirm the change with the exporting team, then add a new contract version and a mapping in kk/sources.py (see runbooks/recovery.md#schema-change).
Traceback (most recent call last):
  File "/home/jovyan/work/jobs/rebuild.py", line 157, in <module>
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
  /home/jovyan/data/drill_b/clickstream/ingest_date=2026-10-03/part-00000-v2.parquet: column 'event_type' (string) is missing; new column(s) ['event_name', 'ingest_date'] present - renamed?
Fix: confirm the change with the exporting team, then add a new contract version and a mapping in kk/sources.py (see runbooks/recovery.md#schema-change).
## AFTER
|t         |snapshot_id        |committed_at           |
|events    |5895054499131025642|2026-12-13 21:31:18.571|
|products  |9021283580394974605|2026-12-13 21:38:58.075|
|promotions|8330976064817914028|2026-12-13 21:38:58.674|
|run_id                        |status |err                                                                                                                                                                                                                                                                                                           |
|rebuild-20261213T213854-b642dc|RUNNING|NULL                                                                                                                                                                                                                                                                                                          |
|rebuild-20261213T213854-b642dc|FAILED |ContractViolation: SCHEMA CONTRACT BROKEN for click_platform: 1 problem(s) in 1 file(s). Nothing was written.\n  /home/jovyan/data/drill_b/clickstream/ingest_date=2026-10-03/part-00000-v2.parquet: column 'event_type' (string) is missing; new column(s) ['event_name', 'ingest_date'] present - renamed?\n|

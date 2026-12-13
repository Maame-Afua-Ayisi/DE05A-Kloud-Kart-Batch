## BEFORE
|t         |snapshot_id        |committed_at           |
|events    |5895054499131025642|2026-12-13 21:31:18.571|
|products  |9021283580394974605|2026-12-13 21:38:58.075|
|promotions|8330976064817914028|2026-12-13 21:38:58.674|
run: FAILED (exit 1)
[run] rebuild-20261213T214033-c6bf06 FAILED: ContractViolation: SCHEMA CONTRACT BROKEN for click_platform: 1 problem(s) in 1 file(s). Nothing was written.
  /home/jovyan/data/drill_b/clickstream/ingest_date=2026-10-03/part-00000-v2.parquet: column 'event_type' (string) is missing; new column(s) ['event_name'] present - renamed?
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
  /home/jovyan/data/drill_b/clickstream/ingest_date=2026-10-03/part-00000-v2.parquet: column 'event_type' (string) is missing; new column(s) ['event_name'] present - renamed?
Fix: confirm the change with the exporting team, then add a new contract version and a mapping in kk/sources.py (see runbooks/recovery.md#schema-change).
## AFTER
|t         |snapshot_id        |committed_at           |
|events    |5895054499131025642|2026-12-13 21:31:18.571|
|products  |9021283580394974605|2026-12-13 21:38:58.075|
|promotions|8330976064817914028|2026-12-13 21:38:58.674|
|run_id                        |status |err                                                                                                                                                                                                                                                                                                           |
|rebuild-20261213T214033-c6bf06|FAILED |ContractViolation: SCHEMA CONTRACT BROKEN for click_platform: 1 problem(s) in 1 file(s). Nothing was written.\n  /home/jovyan/data/drill_b/clickstream/ingest_date=2026-10-03/part-00000-v2.parquet: column 'event_type' (string) is missing; new column(s) ['event_name'] present - renamed?\nFix: confirm th|
|rebuild-20261213T214033-c6bf06|RUNNING|NULL                                                                                                                                                                                                                                                                                                          |

## Runbook §5 step 2: read the footer of the named file (21:41:09)
event_id: string
session_id: string
customer_id: int64
product_id: int32
event_name: string
event_ts: timestamp[us, tz=UTC]
price_pesewas: int64
device: string
city: string
referrer: string
order_id: string
app_version: string

## compared with a file of the current contract
event_id: string
session_id: string
customer_id: int64
product_id: int32
event_type: string
event_ts: timestamp[us, tz=UTC]
price_pesewas: int64
device: string
city: string
referrer: string
order_id: string
app_version: string
history files before: 9258
453
history files after: 9258
dev
history
scale_0.03
scale_0.04
scale_0.05
scale_0.1
scale_0.2
scale_0.3
scale_0.5
scale_2.0

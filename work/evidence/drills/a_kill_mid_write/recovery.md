# Drill A recovery, following runbooks/recovery.md

## §1 step 1: is a job process alive? (21:28:50)
(no java process)

## §1 step 3: is there a FAILED row with an error?
|run_id                        |status |
|rebuild-20261213T212717-108a71|RUNNING|
-> RUNNING only, no process: killed (§2). Log tail:
26/12/13 21:27:17 WARN SparkStringUtils: Truncated the string representation of a plan since it was too large. This behavior can be adjusted by setting 'spark.sql.debug.maxToStringFields'.
[run] rebuild-20261213T212717-108a71 RUNNING scope=2025-12

## kernel log (to tell an OOM kill from an outside kill)
[23507.214209] Memory cgroup out of memory: Killed process 28908 (java) total-vm:9256816kB, anon-rss:5697152kB, file-rss:23180kB, shmem-rss:0kB, UID:1000 pgtables:12700kB oom_score_adj:0
-> last OOM entry is the T8 incident (20:59); this kill was not an OOM kill

## §1 step 4: last commits (older than the run start 21:27:17 => not changed by it)
|events|8366391012417626834|2026-12-13 20:00:13.76|
|order_lines|6149937795663361920|2026-12-13 20:00:25.583|
|promo_performance|7507096817403713420|2026-12-13 20:00:58.275|
|daily_category_metrics|246006752635423357|2026-12-13 20:00:31.847|

## §2 step 2: mark ABANDONED (21:29:36)
|run_id                        |status   |finished_at               |
|rebuild-20261213T212717-108a71|ABANDONED|2026-12-13 21:29:44.345904|
|rebuild-20261213T212717-108a71|RUNNING  |NULL                      |

## §2 step 3: leaked scratch directory (21:29:56)
508M	/tmp/blockmgr-5ba75b8a-6830-4578-9347-89ca4ab07c62
46M	/tmp/spark-1c961139-b5cf-476c-9813-b3c473ad0f95
4.0K	/tmp/spark-50938adb-06a6-425b-8ed5-edc8d4d5026d
removed

## §2 step 5: orphan files left by the killed write
|referenced_files|
|732             |
files on disk: 832
new since the run started: 3
## §2 step 4 / §3: re-run and verify (21:30:12)
[run] rebuild-20261213T213037-5f85c2 RUNNING scope=2025-12
[recon] clickstream  raw      rows read in scope                                 6,785,351
[recon] clickstream  raw      of which legacy storefront                                 0
[recon] clickstream  removed  duplicate event_id (platform re-send)                      0
[recon] clickstream  curated  rows written to kk.events                          6,785,351
[recon] orders       raw      rows read in scope                                   321,352
[recon] orders       removed  older export of a line re-exported later                   0
[recon] orders       curated  rows written to kk.order_lines                       321,352
[recon] orders       changed  order time moved back 1h (gateway lag), kept         137,903
[recon] orders       check    order with no purchase event (time kept as recorded)              0
[recon] orders       check    order/purchase gap > 5 min not explained by the gateway              0
[recon] orders       changed  Finance correction applied, kept                           0
[run] rebuild-20261213T213037-5f85c2 SUCCEEDED in 85.3s
WALL_SECONDS=93.835386424
{
 "month": "2025-12",
 "events": {
  "rows_before": 6785351,
  "rows_after": 6785351,
  "only_before": 0,
  "only_after": 0,
  "other_month_files_before": 701,
  "other_month_files_changed": 0,
  "identical": true
 },
 "order_lines": {
  "rows_before": 321352,
  "rows_after": 321352,
  "only_before": 0,
  "only_after": 0,
  "other_month_files_before": 23,
  "other_month_files_changed": 0,
  "identical": true
 }
}
finished 21:33:03

## BEFORE (2026-12-13T21:26:32Z)
|t          |snapshot_id        |committed_at           |
|events     |8366391012417626834|2026-12-13 20:00:13.76 |
|order_lines|6149937795663361920|2026-12-13 20:00:25.583|
|rows_in_month|ids    |
|6785351      |6785351|
|run_id                            |status   |started_at                |finished_at               |
|maintenance-20261213T200136-b32808|SUCCEEDED|2026-12-13 20:01:36.725746|2026-12-13 20:02:05.510981|
|maintenance-20261213T200136-b32808|RUNNING  |2026-12-13 20:01:36.725746|NULL                      |
|rebuild-20261213T195932-ec46a6    |SUCCEEDED|2026-12-13 19:59:32.845679|2026-12-13 20:00:58.517859|
parquet files on disk under kk/events/data: 829
killing driver at 2026-12-13T21:27:59Z during: [('overwrite at <unknown>:0', 1, 21)]
## AFTER KILL (2026-12-13T21:28:03Z)
|t          |snapshot_id        |committed_at           |
|events     |8366391012417626834|2026-12-13 20:00:13.76 |
|order_lines|6149937795663361920|2026-12-13 20:00:25.583|
|rows_in_month|ids    |
|6785351      |6785351|
|run_id                            |status   |started_at                |finished_at               |
|rebuild-20261213T212717-108a71    |RUNNING  |2026-12-13 21:27:17.997957|NULL                      |
|maintenance-20261213T200136-b32808|RUNNING  |2026-12-13 20:01:36.725746|NULL                      |
|maintenance-20261213T200136-b32808|SUCCEEDED|2026-12-13 20:01:36.725746|2026-12-13 20:02:05.510981|
parquet files on disk under kk/events/data: 832

# Run killed before publish (2026-12-14): timing set stopped to fix a cost found in the cold run

Before kill (refs):
|t     |name                                |snapshot_id        |
|events|main                                |4074401699814226200|
|events|audit_rebuild_20261214T103912_230dcf|4074401699814226200|
|t          |name                                |snapshot_id        |
|order_lines|audit_rebuild_20261214T103912_230dcf|3768420487281543054|
|order_lines|main                                |3768420487281543054|
   4455       02:09 /opt/java/openjdk/bin/java -cp /usr/local/spark/conf/:/usr/l
   4510       02:07 python3 /home/jovyan/work/jobs/rebuild.py --full
   5534       00:00 bash -c ps -eo pid,etime,args | grep '[r]ebuild.py' | cut -c
After kill (refs):
|t     |name                                |snapshot_id        |main_rows|
|events|main                                |4074401699814226200|107493893|
|events|audit_rebuild_20261214T103912_230dcf|4074401699814226200|107493893|
|t          |name                                |snapshot_id        |main_rows|
|order_lines|audit_rebuild_20261214T103912_230dcf|3768420487281543054|5089479  |
|order_lines|main                                |3768420487281543054|5089479  |
|run_id                        |status |started_at                |
|rebuild-20261214T103912-230dcf|RUNNING|2026-12-14 10:39:12.066542|

Cleanup per runbook §2 (ABANDONED row, scratch removed, branch dropped on both tables). Refs now:
|t     |name|
|events|main|
|t          |name|
|order_lines|main|

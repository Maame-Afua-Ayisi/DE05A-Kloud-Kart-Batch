"""Recompute the derived tables (kk.daily_category_metrics, kk.promo_performance)
from the curated tables as they are now. Use after rolling a curated table
back (docs/runbooks/recovery.md); rebuild and corrections already call this logic.

    ./kloudkart summaries
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # work/pipeline
from kloudkart import config  # noqa: E402
from kloudkart.publish import promo  # noqa: E402
from kloudkart.runlog import RunLog  # noqa: E402

s = config.Settings()
spark = config.spark_session("kk-summaries")
run = RunLog(spark, s, "summaries", "all").start()
try:
    promo.refresh_daily(spark, s, None)
    promo.refresh(spark, s)
    run.succeed()
except BaseException as e:
    run.fail(e)
    raise

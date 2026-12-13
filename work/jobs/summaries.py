"""Recompute the derived tables (kk.daily_category_metrics, kk.promo_performance)
from the curated tables as they are now. Use after rolling a curated table
back (runbooks/recovery.md); rebuild and corrections already call this logic.

    ./kk summaries
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kk import config, promo  # noqa: E402
from kk.runlog import RunLog  # noqa: E402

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

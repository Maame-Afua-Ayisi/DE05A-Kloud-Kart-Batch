import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "jobs"))


@pytest.fixture(scope="session")
def spark():
    from kk import config
    s = config.spark_session("kk-tests", {"spark.sql.shuffle.partitions": "4", "spark.ui.enabled": "false",
                                          "spark.eventLog.enabled": "false"})
    yield s
    s.stop()

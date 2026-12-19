import os
import sys

import pytest

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "pipeline"))              # the kloudkart package
sys.path.insert(0, os.path.join(HERE, "..", "pipeline", "commands"))  # `import rebuild` in the audit tests


@pytest.fixture(scope="session")
def spark():
    from kloudkart import config
    s = config.spark_session("kk-tests", {"spark.sql.shuffle.partitions": "4", "spark.ui.enabled": "false",
                                          "spark.eventLog.enabled": "false"})
    yield s
    s.stop()

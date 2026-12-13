"""Paths, table names and the Spark session, in one place.

Everything a job needs comes from the environment (set in .env / compose) or
from these defaults; nothing secret is read or written here.
"""
import os
from dataclasses import dataclass

from pyspark.sql import SparkSession

CATALOG = "lake"


@dataclass(frozen=True)
class Settings:
    data_root: str = os.environ.get("KK_DATA_ROOT", "/home/jovyan/data/history")
    namespace: str = os.environ.get("KK_NAMESPACE", "kk")
    # how many days after a month ends a late event can still arrive; the
    # reconciliation proves nothing arrives later than this (data_findings F7)
    late_arrival_days: int = int(os.environ.get("KK_LATE_DAYS", "7"))

    def t(self, name: str) -> str:
        return f"{CATALOG}.{self.namespace}.{name}"


# Performance settings are set here, in code, deliberately (spark-defaults.conf
# only carries plumbing). Each one is justified in decisions/ and measured in
# runtime_report.md; KK_SPARK_CONF lets an experiment override one at a time
# ("k=v;k=v") without editing code.
TUNED = {
    "spark.sql.session.timeZone": "UTC",
    "spark.sql.adaptive.enabled": "true",
    "spark.sql.adaptive.coalescePartitions.enabled": "true",
    "spark.sql.adaptive.skewJoin.enabled": "true",
    "spark.sql.shuffle.partitions": "64",
    "spark.sql.adaptive.advisoryPartitionSizeInBytes": "128m",
    "spark.sql.files.maxPartitionBytes": "128m",
    "spark.sql.parquet.enableVectorizedReader": "true",
    "spark.sql.iceberg.check-ordering": "true",
}


def spark_session(app: str, extra: dict | None = None) -> SparkSession:
    b = SparkSession.builder.appName(app)
    conf = dict(TUNED)
    for kv in filter(None, os.environ.get("KK_SPARK_CONF", "").split(";")):
        k, v = kv.split("=", 1)
        conf[k.strip()] = v.strip()
    conf.update(extra or {})
    for k, v in conf.items():
        b = b.config(k, v)
    spark = b.getOrCreate()
    spark.sparkContext.setLogLevel("WARN")
    return spark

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
    # reconciliation proves nothing arrives later than this (data_findings F-10)
    late_days: int = int(os.environ.get("KK_LATE_DAYS", "7"))

    def t(self, name: str) -> str:
        return f"{CATALOG}.{self.namespace}.{name}"


# Performance settings are set here, in code, deliberately (spark-defaults.conf
# only carries plumbing). Each one is justified in docs/decisions/ and measured in
# docs/runtime_report.md; KK_SPARK_CONF lets an experiment override one at a time
# ("k=v;k=v") without editing code.
TUNED = {
    "spark.sql.session.timeZone": "UTC",
    "spark.sql.adaptive.enabled": "true",
    "spark.sql.adaptive.coalescePartitions.enabled": "true",
    "spark.sql.adaptive.skewJoin.enabled": "true",
    "spark.sql.shuffle.partitions": "64",
    # T4/T7: 128m let AQE squeeze the summary count-distinct into 6 tasks that
    # spilled 4-6 GB; with zstd shuffle (smaller bytes per row) 32m gives the
    # same task sizes as 64m did with lz4.
    "spark.sql.adaptive.advisoryPartitionSizeInBytes": "32m",
    # T6: zstd halves shuffle files (17.3 -> 8.7 GB at 1x) for ~8% CPU; chosen
    # because the 3x run would not fit on disk with lz4 (postmortem 2026-12-13).
    "spark.io.compression.codec": "zstd",
    # T5: list the 9,199 raw paths on the driver instead of a 9,199-task job (-29 s).
    "spark.sql.sources.parallelPartitionDiscovery.threshold": "100000",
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

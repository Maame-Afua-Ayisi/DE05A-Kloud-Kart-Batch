"""One row per job run in kk.pipeline_runs: how anyone (or the 3 a.m. on-call)
tells whether a run finished. A run is finished only if a SUCCEEDED row exists
for its run_id; a RUNNING row with no matching end row means it died."""
import datetime as dt
import json
import time
import uuid

from pyspark.sql import Row


class RunLog:
    def __init__(self, spark, settings, job: str, scope: str):
        self.spark, self.s, self.job, self.scope = spark, settings, job, scope
        self.run_id = f"{job}-{dt.datetime.utcnow():%Y%m%dT%H%M%S}-{uuid.uuid4().hex[:6]}"
        self.t0 = time.time()
        self.started = dt.datetime.utcnow()
        self.detail = {}

    def _write(self, status: str, finished=None):
        row = Row(run_id=self.run_id, job=self.job, scope=self.scope, status=status,
                  started_at=self.started, finished_at=finished,
                  seconds=round(time.time() - self.t0, 1) if finished else None,
                  detail=json.dumps(self.detail, default=str))
        schema = self.spark.table(self.s.t("pipeline_runs")).schema
        self.spark.createDataFrame([row], schema).writeTo(self.s.t("pipeline_runs")).append()

    def start(self):
        self._write("RUNNING")
        print(f"[run] {self.run_id} RUNNING scope={self.scope}", flush=True)
        return self

    def succeed(self):
        self._write("SUCCEEDED", dt.datetime.utcnow())
        print(f"[run] {self.run_id} SUCCEEDED in {time.time() - self.t0:,.1f}s", flush=True)

    def fail(self, err: BaseException):
        self.detail["error"] = f"{type(err).__name__}: {err}"[:4000]
        try:
            self._write("FAILED", dt.datetime.utcnow())
        finally:
            print(f"[run] {self.run_id} FAILED: {self.detail['error'][:500]}", flush=True)


def snapshot_id(spark, table: str):
    r = spark.sql(f"SELECT snapshot_id FROM {table}.snapshots ORDER BY committed_at DESC LIMIT 1").first()
    return r[0] if r else None

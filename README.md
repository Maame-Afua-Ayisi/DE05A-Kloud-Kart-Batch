# Lab 05A: Two years of Kloud Kart history (Spark + Iceberg batch)

- **Cohort:** `cohort_1`
- **Contents:** the curated history pipeline, its evidence, and the documents the brief asks for.
- **Progress tracker:** `PROGRESS.md`

## Deliverables

| Brief asks for | Where |
|---|---|
| Data findings, ranked; full reconciliation; decoys | [`data_findings.md`](data_findings.md) |
| Pipeline: full rebuild, single month, promotion-performance table, maintenance job | `./kk rebuild --full`, `./kk rebuild --month YYYY-MM`, `kk.promo_performance`, `./kk maintenance` (see below) |
| 4–6 ADRs | [`decisions/`](decisions/) |
| Runtime report | [`runtime_report.md`](runtime_report.md) |
| One-page memo to Nana (business language) | [`memo_to_nana.md`](memo_to_nana.md) |
| One improvement beyond the brief | [`improvement.md`](improvement.md) |
| Recovery runbook | [`runbooks/recovery.md`](runbooks/recovery.md) |
| Postmortems | [`postmortems/`](postmortems/) |

## Environment

- Everything runs in the lab's Docker Compose environment: Spark 4 CPUs / 6 GB, and the Pandas "laptop" at
  2 CPUs / 2 GB, no swap.
- `docker-compose.yml` is the provided one, with one change: the image can be overridden with `SPARK_IMAGE` in
  `.env`.
  - The pinned image (`quay.io/jupyter/pyspark-notebook:2026-07-13`) could not be pulled from this build
    environment: quay.io was blocked by its network proxy.
  - An equivalent image was built from `docker/Dockerfile` (Spark 4.1.2, Java 21, Python venv) and used through
    `SPARK_IMAGE=kk-pyspark:4.1.2`. The resource limits are unchanged and were verified with `docker inspect`
    (`runtime_report.md`, "Environment").
- `.env` holds the cohort, the Jupyter token and that image name. It is **not committed**; `.env.example` shows
  the variables.

```bash
cp .env.example .env                       # set COHORT=cohort_1 and a JUPYTER_TOKEN
docker compose up -d spark                 # + `--profile history up -d spark-history` for the history server (18080)
docker compose run --rm spark python /home/jovyan/tools/generate_history.py --cohort cohort_1 --out /home/jovyan/data/history
```

## Commands

Every job runs inside the Spark container through `./kk`:

| Command | What it does |
|---|---|
| `./kk rebuild --full` | Whole curated history from the raw exports (about 10 min) |
| `./kk rebuild --month 2025-11` | One month only, atomically; nothing else touched (about 1.5–2 min) |
| `./kk corrections [--file F]` | Load a Finance correction list, apply it with an audit trail and before/after tags |
| `./kk summaries` | Recompute `promo_performance` and `daily_category_metrics` (after a rollback) |
| `./kk maintenance [--dry-run]` | Compaction (recent partitions), manifest rewrite, snapshot expiry, orphan clean-up |
| `./kk change-requests` | One-off: applied CR-1 and CR-2 to the existing tables, with evidence |
| `./kk diagnose [--root R]` | Profile every raw row (data_findings evidence) |
| `./kk sql "SELECT …" [--json f]` | Ad-hoc SQL on the `lake` catalog |
| `./kk test` | Unit tests (13) |

Environment variables passed through:

- `KK_DATA_ROOT`: raw exports; comma-separated for stacked volume tests.
- `KK_NAMESPACE`: catalog namespace (default `kk`).
- `KK_LATE_DAYS`: late-arrival window (default 7).
- `KK_SPARK_CONF`: `k=v;k=v` overrides, used for tuning experiments only.

## Tables (`lake.kk.*`, Iceberg v2, zstd)

| Table | Grain | Partitioning |
|---|---|---|
| `events` | one row per unique event, both storefronts in one vocabulary | `days(event_ts)` since CR-2 (was months) |
| `order_lines` | latest export of each line, gateway lag removed, corrections applied | `months(order_ts)` |
| `finance_corrections` | every row of every Finance list, with its outcome | none |
| `promo_performance` | one row per promotion: window vs comparison days | none |
| `daily_category_metrics` | day × category funnel and revenue (the improvement) | `months(day)` |
| `products`, `promotions` | reference data | none |
| `pipeline_runs`, `reconciliation` | run log and row accounting for every run | none |

## Code layout

```
kk                      wrapper: ./kk <job>
work/jobs/              spark-submit entry points (rebuild, corrections, maintenance, ...)
work/jobs/kk/           the package: config, schemas, contracts, sources, curate, promo, tables, runlog
work/tests/             unit tests on tiny raw files in the real layouts
work/alternative/       the single-machine alternative (pyarrow/numpy), for ADR 0001
work/experiments/       layout, impact, skew experiments
tools/                  host-side measurement helpers (container memory, stage reports, tuning runs)
work/evidence/          every measurement and log quoted in the documents
```

## Rules this project keeps

- The raw exports are read-only evidence. Nothing under `data/` written by the generator is modified, moved or
  deleted. Everything produced lives in the `lake` catalog or in `work/`.
- Every source is read with an explicit schema. A footer contract check runs before any read.
- No Python UDFs on the hot path.
- Every raw row is reconciled. The run stops if counts do not balance.
- Measurements are taken inside the provided containers, with their limits.
- No secret is written anywhere except `.env`, which is git-ignored.

## Not verified / known gaps

- The shared `templates.md` that the brief refers to was not among the provided materials (the zip and the learning
  path). The documents follow the structure the brief and the learning path describe; this is stated wherever a
  template would apply.
- The original pinned image could not be pulled (see Environment). The Pandas and numpy versions in that image are
  therefore unknown. Ours: pandas 3.0.6, pyarrow 23.0.1, numpy 2.5.5, Spark 4.1.2. The learning path mentions Spark
  4.1.3; the compose file pins 4.1.2.
- The instructor's unannounced drills had not happened at the time of writing. `postmortems/` holds a real incident
  and rehearsals of both drills, each marked as such.

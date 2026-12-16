# Lab 05A: Two years of Kloud Kart history (Spark + Iceberg batch)

- **Cohort:** `cohort_1`
- **Contents:** the curated history pipeline, its evidence, and the documents the brief asks for.
- **Progress tracker:** [`docs/PROGRESS.md`](docs/PROGRESS.md)

## Deliverables

| Brief asks for | Where |
|---|---|
| Data findings, ranked; full reconciliation; decoys | [`docs/data_findings.md`](docs/data_findings.md) |
| Pipeline: full rebuild, single month, promotion-performance table, maintenance job | `./kloudkart rebuild --full`, `./kloudkart rebuild --month YYYY-MM`, `kk.promo_performance`, `./kloudkart maintenance` (see below) |
| 4–6 ADRs (7 written) | [`docs/decisions/`](docs/decisions/) |
| Runtime report | [`docs/runtime_report.md`](docs/runtime_report.md) |
| One-page memo to Nana (business language) | [`docs/memo_to_nana.md`](docs/memo_to_nana.md) |
| One improvement beyond the brief | [`docs/improvement.md`](docs/improvement.md) |
| Recovery runbook | [`docs/runbooks/recovery.md`](docs/runbooks/recovery.md) |
| Postmortems | [`docs/postmortems/`](docs/postmortems/) |

## Headline results (details and evidence in the linked documents)

| | Result |
|---|---|
| Promotions | All 74 beat their comparison days after discounts and gifts; the old report was off by −52% to +40% per promotion (`docs/data_findings.md`) |
| Reconciliation | 107,923,388 raw events = 107,493,893 curated + 429,495 duplicates; 5,310,290 raw order lines = 5,089,479 + 220,811 superseded |
| Pandas report | OOM-killed at today's volume in 2 GiB (largest surviving scale 0.04); also in 6 GiB |
| Single-machine alternative | Works at 1× in 2 GiB (54.8 s, at the limit); OOM at 3×; 0 differences from Spark at 1× and 3× |
| Spark full rebuild | **492 s** median warm with write-audit-publish (A/B against the old code's 617 s, back to back; 521–593 s in earlier sets; target 1,200 s) at 1×; **1,668 s at 3× (misses; single cold run; 1,762 s before write-audit-publish)** |
| Spark one month | **72.9 s** median warm at 1× with write-audit-publish (A/B; 80–81 s median in the timing sets, 85–88 s cold; target 180 s); 163.8 s as the first run after a machine reboot (215.9 s before these changes). At 3×: **136.4 s** median warm, **138.7 s after a container restart (holds)**; 220.8 s before the partial promotion refresh and write-audit-publish |
| Change requests | CR-1 (`correction_reason`) and CR-2 (day partitions) applied in place: events data files untouched, 1 of 24 order-line files rewritten |
| Incidents | 4 real (disk full twice; OOM kill at 3×; drill file written into the raw history), 2 drill rehearsals; every one led to a code or runbook change |

## Environment

- Everything runs in the lab's Docker Compose environment: Spark 4 CPUs / 6 GB, and the Pandas "laptop" at
  2 CPUs / 2 GB, no swap.
- `docker-compose.yml` is the provided one, with one change: the image can be overridden with `SPARK_IMAGE` in
  `.env`.
  - The pinned image (`quay.io/jupyter/pyspark-notebook:2026-07-13`) could not be pulled from this build
    environment: quay.io was blocked by its network proxy.
  - An equivalent image was built from `docker/Dockerfile` (Spark 4.1.2, Java 21, Python venv) and used through
    `SPARK_IMAGE=kk-pyspark:4.1.2`. The resource limits are unchanged and were verified with `docker inspect`
    (`docs/runtime_report.md`, "Environment").
- `.env` holds the cohort, the Jupyter token and that image name. It is **not committed**; `.env.example` shows
  the variables.

```bash
cp .env.example .env                       # set COHORT=cohort_1 and a JUPYTER_TOKEN
docker compose up -d spark                 # + `--profile history up -d spark-history` for the history server (18080)
docker compose run --rm spark python /home/jovyan/tools/generate_history.py --cohort cohort_1 --out /home/jovyan/data/history
```

## Commands

Every job runs inside the Spark container through `./kloudkart`:

| Command | What it does |
|---|---|
| `./kloudkart rebuild --full` | Whole curated history from the raw exports (about 8–9 min); written to an `audit_*` branch, audited, then published (ADR 0007) |
| `./kloudkart rebuild --month 2025-11` | One month only, atomically; nothing else touched; refreshes only the promotions near the month (about 1.5 min) |
| `./kloudkart corrections [--file F]` | Load a Finance correction list, apply it with an audit trail and before/after tags |
| `./kloudkart summaries` | Recompute `promo_performance` (all promotions) and `daily_category_metrics` (after a rollback) |
| `./kloudkart maintenance [--dry-run]` | Compaction (recent partitions), manifest rewrite, snapshot expiry, orphan clean-up |
| `./kloudkart change-requests` | One-off: applied CR-1 and CR-2 to the existing tables, with evidence |
| `./kloudkart diagnose [--root R]` | Profile every raw row (data_findings evidence) |
| `./kloudkart verify-month --month M --events-snap ID --orders-snap ID` | Prove a month reprocess matches the full rebuild and left other months untouched |
| `./kloudkart sql "SELECT …" [--json f]` | Ad-hoc SQL on the `lake` catalog |
| `./kloudkart test` | Unit tests (13) |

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

## Where things are

Three layers: **documents** (`docs/`, what gets read and graded), **code** (`kloudkart` + `work/`), and **evidence**
(`work/evidence/`, every number the documents quote).

```
lab05a/
├── README.md                    this file
├── kloudkart                    the one command: ./kloudkart <job>  (runs work/pipeline/... inside the Spark container)
│
├── docs/                        DELIVERABLES
│   ├── data_findings.md           ranked data problems, reconciliation, decoys
│   ├── runtime_report.md          Pandas failure, Spark timings, tuning, layout, 3x
│   ├── memo_to_nana.md            one-page business memo
│   ├── improvement.md             the improvement beyond the brief
│   ├── PROGRESS.md                checklist of the lab's work items
│   ├── decisions/                 ADRs 0001-0007
│   ├── runbooks/recovery.md       what to do when a run fails
│   └── postmortems/               drills and real incidents
│
├── work/
│   ├── pipeline/                THE PIPELINE (Spark + Iceberg)
│   │   ├── commands/              jobs that WRITE to the curated tables, one per ./kloudkart command
│   │   │   ├── rebuild.py           ./kloudkart rebuild --full | --month YYYY-MM
│   │   │   ├── apply_corrections.py ./kloudkart corrections
│   │   │   ├── change_requests.py   ./kloudkart change-requests  (one-off CR-1 / CR-2)
│   │   │   ├── maintenance.py       ./kloudkart maintenance
│   │   │   └── summaries.py         ./kloudkart summaries
│   │   ├── checks/                READ-ONLY jobs, never change a table
│   │   │   ├── diagnose.py          ./kloudkart diagnose
│   │   │   ├── verify_month.py      ./kloudkart verify-month
│   │   │   └── sql.py               ./kloudkart sql
│   │   └── kloudkart/             shared code, in the order data flows through it
│   │       ├── config.py            paths, table names, tuned Spark settings
│   │       ├── runlog.py            pipeline_runs: did a run finish?
│   │       ├── ingest/              1. READ   schemas.py (explicit schemas), contracts.py (footer checks),
│   │       │                                  sources.py (both storefronts -> one vocabulary)
│   │       ├── clean/               2. CLEAN  curate.py (dedupe, latest export, clock fix, row accounting)
│   │       └── publish/             3. WRITE  tables.py (Iceberg DDL + evolution), promo.py (promotion
│   │                                          and daily summary tables)
│   ├── tests/                   unit tests (./kloudkart test)
│   ├── alternative/             the single-machine (no Spark) version, for ADR 0001
│   ├── experiments/             one script per measurement: impact, layout, skew, improvement, verifiers
│   └── evidence/                logs and results, one folder per topic
│
├── tools/                       run from the host: timings, container memory, stage reports, drills/
│
└── provided resources           docker-compose.yml, docker/, spark-defaults.conf, .env.example,
                                 generate_history.py, analyst_promo_report.py, README.resources.md
```

How a full rebuild flows: `./kloudkart rebuild --full` → `commands/rebuild.py` → `ingest/` (check and read the exports)
→ `clean/` (curate, count every dropped row) → `publish/` (write to an audit branch, check, publish, then refresh
the promotion and daily tables) → `runlog.py` (record SUCCEEDED).

| Document | Built from |
|---|---|
| `docs/data_findings.md` | `./kloudkart diagnose` + `work/experiments/impact.py` |
| `docs/runtime_report.md` | `tools/measure_container.py`, `tools/final_runs.sh`, `tools/tune_run.sh`, `work/experiments/layout.py`, `skew.py` |
| `docs/decisions/0001` | `work/alternative/` + `work/evidence/volume_3x/` |
| `docs/improvement.md` | `work/experiments/improvement.py` |
| `docs/postmortems/` | `tools/drills/` + `work/evidence/drills/`, `work/evidence/incidents/` |

Evidence logs written before 2026-12-16 show the old code paths (`work/jobs/...`, package `kk`, and the `./kk` command, now `./kloudkart`): the code was
reorganised into `work/pipeline/` on that date without changing its behaviour (all unit tests pass unchanged).

## Rules this project keeps

- The raw exports are read-only evidence. Nothing under `data/` written by the generator is modified, moved or
  deleted. Everything produced lives in the `lake` catalog or in `work/`. One breach of the spirit of this rule:
  a drill script added a test file *into* a generator folder through a symlink (12-13 21:40 to 12-14 07:46). No
  generator file was changed; see postmortem 2026-12-14.
- Every source is read with an explicit schema. Footer contract checks and data preflights all run before the
  first write of any table (since drill B).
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
- The instructor's unannounced drills had not happened at the time of writing. `postmortems/` holds three real
  incidents and rehearsals of both drills, each marked as such.
- The 3× results are single runs (each takes about 30 minutes and up to 29 GB of disk), not median-of-3.
- The two 1× full-rebuild sets (593 s and 521 s median warm) differ by machine state, not code (`docs/runtime_report.md` §3).
- 3 orphan data files from drill A remain under `kk/events/data` until a maintenance run after 2026-12-16.

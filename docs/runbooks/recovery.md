# Runbook: recovering the Kloud Kart curated history

- **For:** whoever is on call. No Spark knowledge is assumed beyond running the commands below.
- **Where:** in the project folder, with the containers up: `docker compose up -d spark`.
- **Namespace:** every command acts on `kk` unless `KK_NAMESPACE=<other>` is set in front of it.

## What can and cannot go wrong

- **Each table is replaced in one atomic commit.** A reader sees the old version or the new version, never half.
  A killed or failed job therefore **never** leaves a table half-written.
- **A rebuild writes `events` and `order_lines` to a branch first, not to the live tables** (write-audit-publish,
  ADR 0007). The branch is called `audit_<run id>`. The value checks and the reconciliation run against it. Only
  when all of them pass does the run publish, one table after another:
  1. `products`, `promotions`;
  2. `events`, `order_lines`: `main` is moved to the audited branch (a pointer move, seconds), and the branch is
     dropped;
  3. `reconciliation`;
  4. `daily_category_metrics`, `promo_performance`.

  A run that fails or is killed **before** publishing leaves every live table as it was; at most an `audit_*`
  branch is left behind (§7). A run that dies **during** steps 1–4 can leave tables from different runs, for
  example new events with old summaries. Recovery means: re-run the same scope (§3). Every run is safe to repeat.
- **The raw exports are never written to.** Recovery never involves them.

## §0 Before a full rebuild

- **Free disk:** `df -h /`. A full rebuild needs about 12 GB free at today's volume:
  - about 2 GB of new data files;
  - up to 8.5 GB of shuffle files.

  At 3× the measured peak was **+29 GB** during the run (5.4 GB of new data files, the rest shuffle and spill).
  Old data files stay on disk until snapshot expiry. See postmortem 2026-12-13-disk-full.
  **Each full rebuild also keeps its predecessor as a snapshot (about 2 GB at 1×) for 7 days.** Many rebuilds in
  a few days (benchmarks, repeated recoveries) add up: 16 copies filled the disk on 12-14
  (postmortem 2026-12-14-disk-full-benchmark-snapshots). The benchmark scripts refuse to start below 15 GB free.
- **No leaked scratch files** from an earlier killed run (§2 step 3).
- **Nothing else writing:** step 1 of §1 shows no `spark-submit` process.

## §1 Did the last run finish?

1. **Is a job process alive?**

   ```bash
   docker compose exec spark pgrep -a -x java
   ```

   No output means no job is running. (Every job, including `./kloudkart sql`, is one Java process in the Spark
   container. Do not match on "SparkSubmit" with `pgrep -f` inside `bash -c`: it matches its own command line.)

2. **What does the run log say?** Every job writes a `RUNNING` row when it starts, and a `SUCCEEDED` or `FAILED`
   row when it ends.

   ```bash
   ./kloudkart sql "SELECT run_id, job, scope, status, started_at, finished_at, seconds FROM lake.kk.pipeline_runs ORDER BY started_at DESC LIMIT 12"
   ```

   | What you see for a `run_id` | Process alive? | Meaning |
   |---|---|---|
   | `RUNNING` then `SUCCEEDED` | n/a | Finished. Everything it wrote is published and reconciled |
   | `RUNNING` then `FAILED` | n/a | It stopped itself. Read the error (step 3). Usually nothing was written (preflight or contract), or the tables it had already committed are complete |
   | `RUNNING` only | yes | Still running. Wait; the Spark UI is on port 4040 |
   | `RUNNING` only | **no** | **Killed**: container restart, out of memory, disk full, power. Go to §2 |
   | `ABANDONED` | n/a | A killed run someone already handled |

3. **Why did it fail?**

   ```bash
   ./kloudkart sql "SELECT get_json_object(detail,'$.error') FROM lake.kk.pipeline_runs WHERE run_id='<run_id>' AND status='FAILED'"
   ```

   - `SCHEMA CONTRACT BROKEN …` or `PREFLIGHT FAILED …`: a raw export changed shape or meaning. **Nothing was
     written.** Do not "just re-run". See §5.
   - `ReconciliationError …`: rows did not balance, or a new timing gap appeared. The table it names **was
     committed**. Roll it back (§4) unless the reason is understood.
   - Anything else (I/O, out of memory): an infrastructure failure. Fix the cause, then re-run (§3).
   - **No FAILED row, and the job's log just stops with no Python traceback:** the process was killed from outside.
     Check the host's kernel log for an out-of-memory kill:

     ```bash
     dmesg | grep -E "Memory cgroup out of memory|oom-kill" | tail -3
     ```

     A `java` process killed in the Spark container's memory group means the job needed more memory than the
     container allows (postmortem 2026-12-13-oom-kill-3x-tuning). Do not simply re-run with the same settings and
     volume.

4. **What did each table last commit, and when?**

   ```bash
   ./kloudkart sql "SELECT committed_at, snapshot_id, operation, summary['added-records'] added, summary['deleted-records'] deleted FROM lake.kk.events.snapshots ORDER BY committed_at DESC LIMIT 5"
   ```

   Repeat for `order_lines` and `promo_performance`. A table whose last commit is older than the run's start was
   not changed by that run.

   **After a rollback, the newest snapshot is not the live one** (a rollback moves a pointer and creates no
   snapshot). To see which version readers get, ask the `main` branch:

   ```bash
   ./kloudkart sql "SELECT name, snapshot_id FROM lake.kk.events.refs WHERE name = 'main'"
   ```

   The same applies to a failed audit: the newest snapshot then belongs to the `audit_*` branch the run left
   behind, not to `main` (§7).

## §2 A run was killed

1. Confirm that no `spark-submit` is alive (§1, step 1). **Never do step 2 while a job may still be writing.**
2. Mark the run as handled, so the maintenance job's safety check does not block on it:

   ```bash
   ./kloudkart sql "INSERT INTO lake.kk.pipeline_runs SELECT run_id, job, scope, 'ABANDONED', started_at, current_timestamp(), NULL, '{\"note\": \"process gone; <why>\"}' FROM lake.kk.pipeline_runs WHERE run_id = '<run_id>' AND status = 'RUNNING'"
   ```

3. **Remove Spark's leaked scratch directory.** A killed process cannot clean up its shuffle and spill files. They
   are not table data: they live in the container's `/tmp`, and nothing else ever uses them. After a 3× kill this
   was 21 GB, enough to make the re-run fail for lack of disk. Only when step 1 shows no Java process:

   ```bash
   docker compose exec spark bash -c 'pgrep -x java && { echo "a job is running: stop"; exit 1; }; du -sh /tmp/blockmgr-* /tmp/spark-* 2>/dev/null; rm -rf /tmp/blockmgr-* /tmp/spark-*'
   ```

   A plain `docker compose restart spark` does **not** remove them (tested: /tmp survives a restart); recreating
   the container (`docker compose up -d --force-recreate spark`) does.
4. **Drop the run's audit branch, if it left one** (§7, step 3). A killed rebuild leaves its `audit_*` branch on
   `events` and `order_lines` with whatever it had written; the live tables were not touched.
5. Re-run the same scope (§3): `--full` or `--month YYYY-MM`, as in the run's `scope` column.
6. **Leave the orphan files alone.** A killed write leaves data files that no snapshot references. They are
   invisible to readers and harmless. The weekly `./kloudkart maintenance` (§6; run by hand, there is no scheduler) deletes them once they are older than 72
   hours. Iceberg refuses to delete orphans younger than 24 hours, because a running write's files look exactly the
   same. Do not work around that.

## §3 Re-run, or re-run one month safely

```bash
./kloudkart rebuild --month 2025-11     # one month: about 1.5-2 minutes
./kloudkart rebuild --full              # everything: about 10 minutes
```

What a month run does:

- It reads the month's own arrival folders **plus the first 7 days after it**, for late arrivals, and every order
  export dated after the month began, for re-exports.
- It replaces only that month's rows, in one commit per table. Other months' files are untouched.
- It re-applies Finance corrections from `kk.finance_corrections`.
- It recomputes the daily metrics for the month. In the promotion table it recomputes only the promotions whose
  window or comparison days touch the month; the log line `[promo] partial refresh: N promotions` says how many.
  It does a full refresh instead (log: `[promo] full refresh: all promotions`, with the reason in the run log's
  `promo_refresh` detail) when the table is empty, `promotions` or `products` changed, or `events` / `order_lines`
  moved by more than this run's own commit since the last refresh, for example after a rollback or a correction.
- It stops before reading any data if a raw file breaks its contract (§5). It stops before *publishing* if the
  rows it wrote fail the audit or the reconciliation; they stay on an `audit_*` branch (§7).

To prove that a re-run changed only what it should:

```bash
tools/reprocess_and_verify.sh 2025-11 my-label
```

The script records the snapshot ids, re-runs the month, then compares the month row by row with its previous state
(EXCEPT ALL both ways). It also checks that no file outside the month changed. Expect `identical: true` and
`other_month_files_changed: 0` when the inputs have not changed.

## §4 Roll a table back to a known-good version

1. **Find the version.** The `fc-*` and `cr-*` tags are kept for 10 years; `last-good` for 90 days (it is moved
   forward by every successful run anyway).

   ```bash
   ./kloudkart sql "SELECT name, type, snapshot_id FROM lake.kk.order_lines.refs"
   ./kloudkart sql "SELECT committed_at, snapshot_id, operation FROM lake.kk.order_lines.snapshots ORDER BY committed_at DESC"
   ```

   | Tag | Set by | Points at |
   |---|---|---|
   | `last-good` | every successful rebuild, on `events`, `order_lines`, `daily_category_metrics`, `promo_performance` | the state right after the last reconciled run |
   | `fc-<date>-before` / `fc-<date>-after` | `./kloudkart corrections` | before and after each Finance list |
   | `cr-2026-12-before` / `cr-2026-12-after` | `./kloudkart change-requests` | before and after the mid-lab change requests |

2. **Look before you move.** Time travel reads an old version without changing anything:

   ```bash
   ./kloudkart sql "SELECT count(*), sum(net_revenue_ghs) FROM lake.kk.order_lines VERSION AS OF 'last-good'"
   ```

3. **Roll back.** This is a metadata change: instant, and itself reversible.

   ```bash
   ./kloudkart sql "CALL lake.system.set_current_snapshot(table => 'lake.kk.order_lines', ref => 'last-good')"
   # or, by id:
   ./kloudkart sql "CALL lake.system.rollback_to_snapshot('lake.kk.order_lines', <snapshot_id>)"
   ```

4. **Recompute what is derived from it:**

   ```bash
   ./kloudkart summaries
   ```

   This refreshes `daily_category_metrics` and `promo_performance` from the rolled-back tables (about 80 s at
   today's volume). It always rebuilds the whole promotion table and records the input snapshots, so the next
   month run can go back to refreshing only the promotions it touches. Check that the procedure's output shows `current_snapshot_id` = the target, and confirm with
   the `main` query in §1 step 4: `.snapshots` ordered by time will still show the newer, no-longer-live snapshot
   first.

   Rehearsed 2026-12-13 on `kk.order_lines` (roll back, summaries, undo, summaries):
   `work/evidence/drills/a_kill_mid_write/rollback_rehearsal.md`.
5. **Record it:** add a line to `postmortems/` saying what was rolled back, from which snapshot to which, and why.
6. **Undo the rollback, if needed:** `set_current_snapshot` again, to the snapshot id that was current before
   step 3. It is listed in `.snapshots` until it expires (7 days and at least the last 10 are kept).

## §5 A raw export changed shape (a schema contract broke)

**Symptom.** The run is `FAILED` with an error like this:

```
SCHEMA CONTRACT BROKEN for click_platform ... missing column 'event_type' (renamed?) ... Nothing was written.
```

The message names the files, the columns, and the closest known contract.

1. **Nothing to roll back.** The check runs on file footers before any data is read.
2. **Identify the change.** Read the footer of one named file:

   ```bash
   docker compose exec spark python -c "import pyarrow.parquet as pq; print(pq.read_schema('<file>'))"
   ```

   Then establish what the change means: a rename, a new unit, or a new meaning. Ask the producing team. A changed
   *name* is easy; a changed *meaning* (unit, time zone, vocabulary) is the dangerous kind.
3. **Decide.**
   - **Teach the pipeline the new shape.** Add a contract family in `work/pipeline/kloudkart/ingest/contracts.py` and its schema in
     `work/pipeline/kloudkart/ingest/schemas.py`. Map it in `work/pipeline/kloudkart/ingest/sources.py` onto the curated columns. Add a unit test with a tiny file in the
     new shape (see `tests/test_pipeline_logic.py`). Run `./kloudkart test`, then re-run the affected scope.
   - Or **wait for a corrected export**, if the change is a mistake by the producer.
4. **Never** loosen the check, read with schema inference, or edit the raw file.

The same applies to a `PREFLIGHT FAILED` or `AUDIT FAILED` error, such as an unknown event name, a price unit
change, a late arrival beyond the window, or an unknown status. For those, nothing was published, and the rows the
run wrote are kept on its audit branch for inspection (§7).

## §6 Routine maintenance (weekly, or after many re-runs)

```bash
./kloudkart maintenance               # compact the last 35 days, rewrite manifests, expire >7-day snapshots (keep 10 + tags), remove orphans >72 h
./kloudkart maintenance --dry-run     # report what orphan clean-up would delete
```

It writes a report to `work/evidence/maintenance/<run>.json`.

- Do **not** compact a wider range without `--where`. After a partition change, an unscoped compaction rewrites the
  whole history (ADR 0006).

## §7 An audit failed: inspect, then drop the audit branch

**Symptom.** The run is `FAILED` with `AUDIT FAILED - nothing was published; the rows are staged on branch
'audit_rebuild_...'`, or a reconciliation error, and the log ends with `[audit] nothing published; branch ... left`.

1. **Nothing to roll back.** `main` of every table is as it was before the run (check with the `refs` query in §1).
2. **Look at what the run would have published.** The branch is a full table version, readable like any other:

   ```bash
   ./kloudkart sql "SELECT name, snapshot_id FROM lake.kk.events.refs"
   ./kloudkart sql "SELECT source_file, count(*), avg(price_ghs) FROM lake.kk.events.branch_<branch> WHERE event_ts >= '2025-12-01' GROUP BY 1 ORDER BY 3 DESC LIMIT 20"
   ```

   The error names the folders or files; the branch shows the rows exactly as they were curated from them.
3. **Drop the branch** once it is understood (it pins its data files until then; nothing else uses it):

   ```bash
   ./kloudkart sql "ALTER TABLE lake.kk.events DROP BRANCH \`<branch>\`"
   ./kloudkart sql "ALTER TABLE lake.kk.order_lines DROP BRANCH \`<branch>\`"
   ```

   A run that failed in the events audit created the branch on both tables; drop it from both. The next maintenance
   run removes the branch's files once they are older than 72 hours.
4. Fix the cause as in §5, then re-run the scope (§3).

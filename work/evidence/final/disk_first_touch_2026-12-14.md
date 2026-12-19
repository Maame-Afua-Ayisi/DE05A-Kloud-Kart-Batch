# Why the first cold month run after a host restart took 215.9 s (2026-12-14)

Host restarted at about 08:31 UTC (uptime 0 min). Docker restarted; limits re-verified (4 CPUs, 6 GiB, no swap).

## Spark evidence
`month_2025-12_after_reorder_cold.md` vs `month_2025-12_cold.md` (12-13): every stage within about 1 s, except
stage 70, the promotion-table scan over the whole curated events table (123 tasks): **108.4 s vs 12.7 s**
(task p50 6.64 s vs 1.24 s). Shuffle and spill totals identical (564 MiB, 0 spill).

## Host disk read throughput, no Spark running, page cache dropped (`echo 3 > /proc/sys/vm/drop_caches`)
Read with `find … -name '*.parquet' -print0 | xargs -0 cat | wc -c`:

| What | When | MiB | Seconds | MiB/s |
|---|---|---|---|---|
| `kk/events/data` (Iceberg files, all snapshots) | first read since the restart | 10,854 | 535.2 | **20** |
| raw `history/clickstream/year=2025` | same, cache dropped | 464 | 1.9 | 242 |
| `kk/events/data` | page cache warm | 10,854 | 10.0 | ~1,080 |
| `kk/events/data` | cache dropped again, after one read since the restart | 10,854 | 51.9 | **209** |

The first read of a block after the machine restart is about 10× slower than a later cold read. Dropping
the page cache does not reproduce it. The cause lies in the VM's storage, outside the container, and is not
established further.

## Consequence for the numbers
- `month_2025-12_after_reorder_cold` (215.9 s) measured that first-touch effect, not the method's cold run.
- `month_2025-12_after_reorder_rerun_cold` (118.7 s) is a cold run under the method's conditions (container restarted,
  page cache dropped), taken after the table files had been read once since the restart.
- The full-rebuild set taken that morning (after the earlier restart) also ran its cold run first after a restart.
  A full rebuild reads mostly the raw files, which were not slow on first touch here (242 MiB/s), and that cold run
  was faster than the 12-13 one (633.0 vs 655.1 s). So there is no sign of the effect there; not proven either way.

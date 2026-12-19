Application `local-1797240562512` (kk-rebuild-2025-12), wall 74.0 s, 87 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 9.1 | 8 | 0 | 245 | 262 | 0 | 0 | 4.85 | 5.44 | 1.1 | 18% |
| 2 | collect | 8.6 | 8 | 15 | 0 | 0 | 0 | 0 | 4.93 | 8.35 | 1.7 | 15% |
| 17 | overwrite | 7.3 | 5 | 0 | 262 | 0 | 0 | 0 | 5.64 | 6.12 | 1.1 | 13% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 7.1 | 8 | 15 | 0 | 245 | 0 | 0 | 2.79 | 6.98 | 2.5 | 12% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 3.8 | 9 | 0 | 0 | 22 | 0 | 0 | 1.14 | 2.12 | 1.9 | 6% |
| 6 | collect | 3.1 | 8 | 0 | 0 | 0 | 0 | 0 | 2.28 | 2.87 | 1.3 | 6% |
| 89 | collect | 3.2 | 8 | 0 | 0 | 0 | 0 | 0 | 1.32 | 1.54 | 1.2 | 5% |
| 86 | collect | 3.5 | 8 | 0 | 0 | 1 | 0 | 0 | 1.52 | 2.04 | 1.3 | 5% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 2.0 | 4 | 0 | 6 | 11 | 0 | 0 | 1.88 | 1.89 | 1.0 | 4% |
| 0 | append | 1.6 | 4 | 0 | 0 | 0 | 0 | 0 | 1.22 | 1.46 | 1.2 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 1.2 | 5 | 0 | 22 | 0 | 0 | 0 | 1.06 | 1.08 | 1.0 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 1.7 | 8 | 0 | 0 | 6 | 0 | 0 | 0.40 | 1.58 | 4.0 | 2% |

Totals over all stages: input 43 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

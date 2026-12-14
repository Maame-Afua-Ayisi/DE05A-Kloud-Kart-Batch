Application `local-1797257587552` (kk-rebuild-2025-12), wall 161.2 s, 86 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 24.1 | 32 | 0 | 728 | 795 | 0 | 0 | 2.75 | 4.59 | 1.7 | 19% |
| 2 | collect | 22.4 | 16 | 33 | 0 | 0 | 0 | 0 | 5.08 | 14.90 | 2.9 | 16% |
| 17 | overwrite | 23.4 | 5 | 0 | 795 | 0 | 0 | 0 | 17.85 | 19.48 | 1.1 | 16% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 20.9 | 16 | 33 | 0 | 728 | 0 | 0 | 3.44 | 14.87 | 4.3 | 15% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 8.8 | 28 | 0 | 0 | 68 | 0 | 0 | 1.06 | 2.44 | 2.3 | 6% |
| 6 | collect | 7.6 | 16 | 0 | 0 | 0 | 0 | 0 | 2.75 | 4.10 | 1.5 | 6% |
| 89 | collect | 4.7 | 20 | 0 | 0 | 0 | 0 | 0 | 0.79 | 1.43 | 1.8 | 3% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 3.9 | 4 | 0 | 25 | 32 | 0 | 0 | 3.86 | 3.88 | 1.0 | 3% |
| 86 | collect | 4.2 | 20 | 0 | 0 | 4 | 0 | 0 | 0.66 | 1.92 | 2.9 | 3% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 4.6 | 16 | 0 | 0 | 19 | 0 | 0 | 0.93 | 3.11 | 3.3 | 3% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 3.4 | 28 | 2 | 0 | 6 | 0 | 0 | 0.17 | 2.18 | 13.2 | 3% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 3.2 | 5 | 0 | 68 | 0 | 0 | 0 | 2.29 | 2.33 | 1.0 | 2% |

Totals over all stages: input 70 MiB, shuffle read 1,665 MiB, shuffle write 1,665 MiB, spill memory 0 MiB, spill disk 0 MiB.

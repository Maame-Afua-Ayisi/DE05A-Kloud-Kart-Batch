Application `local-1797192137494` (kk-rebuild-full), wall 1,758.8 s, 65 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | $anonfun$withThreadLocalCaptured$2 | 502.0 | 64 | 0 | 11,444 | 12,497 | 66,560 | 8,548 | 30.60 | 36.35 | 1.2 | 29% |
| 4 | collect | 307.1 | 621 | 45 | 0 | 1 | 0 | 0 | 0.30 | 24.71 | 82.1 | 18% |
| 13 | overwrite | 313.3 | 69 | 0 | 12,497 | 0 | 0 | 0 | 18.03 | 27.11 | 1.5 | 18% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 262.6 | 621 | 45 | 0 | 11,444 | 0 | 0 | 0.28 | 18.61 | 65.8 | 16% |
| 37 | $anonfun$withThreadLocalCaptured$2 | 112.5 | 69 | 7 | 0 | 1,144 | 0 | 0 | 6.49 | 7.72 | 1.2 | 7% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 39.4 | 69 | 7 | 0 | 0 | 0 | 0 | 2.31 | 3.08 | 1.3 | 2% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 29.4 | 64 | 0 | 1,144 | 4 | 0 | 0 | 1.77 | 2.69 | 1.5 | 2% |
| 24 | $anonfun$withThreadLocalCaptured$2 | 27.5 | 16 | 0 | 409 | 512 | 4,352 | 89 | 6.01 | 9.72 | 1.6 | 2% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 26.9 | 69 | 7 | 0 | 24 | 0 | 0 | 1.46 | 2.51 | 1.7 | 2% |
| 28 | overwrite | 23.0 | 5 | 0 | 512 | 0 | 0 | 0 | 17.64 | 18.66 | 1.1 | 1% |
| 16 | collect | 16.6 | 19 | 0 | 0 | 0 | 0 | 0 | 3.98 | 5.99 | 1.5 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 16.7 | 19 | 0 | 0 | 315 | 0 | 0 | 3.00 | 7.28 | 2.4 | 1% |

Totals over all stages: input 174 MiB, shuffle read 26,246 MiB, shuffle write 26,246 MiB, spill memory 70,912 MiB, spill disk 8,637 MiB.

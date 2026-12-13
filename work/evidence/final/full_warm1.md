Application `local-1797189748506` (kk-rebuild-full), wall 589.4 s, 68 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | $anonfun$withThreadLocalCaptured$2 | 126.0 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.53 | 11.35 | 1.5 | 23% |
| 13 | overwrite | 114.7 | 20 | 0 | 4,158 | 0 | 0 | 0 | 22.85 | 25.46 | 1.1 | 20% |
| 4 | collect | 106.4 | 303 | 23 | 0 | 0 | 0 | 0 | 0.23 | 23.18 | 99.1 | 19% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 86.2 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.19 | 16.53 | 87.9 | 16% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 33.0 | 123 | 6 | 0 | 343 | 0 | 0 | 1.02 | 2.32 | 2.3 | 6% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 16.9 | 5 | 0 | 133 | 169 | 1,344 | 51 | 13.18 | 13.56 | 1.0 | 3% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 11.1 | 123 | 6 | 0 | 6 | 0 | 0 | 0.34 | 0.98 | 2.9 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 12.8 | 13 | 0 | 343 | 1 | 0 | 0 | 3.06 | 3.90 | 1.3 | 2% |
| 75 | $anonfun$withThreadLocalCaptured$2 | 8.8 | 123 | 6 | 0 | 0 | 0 | 0 | 0.26 | 0.96 | 3.8 | 2% |
| 16 | collect | 8.6 | 9 | 0 | 0 | 0 | 0 | 0 | 4.07 | 4.56 | 1.1 | 1% |
| 29 | overwrite | 8.9 | 5 | 0 | 169 | 0 | 0 | 0 | 7.13 | 7.31 | 1.0 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 8.3 | 9 | 0 | 0 | 106 | 0 | 0 | 2.68 | 6.17 | 2.3 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

Application `local-1797250033337` (kk-rebuild-full), wall 539.4 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 142.3 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 8.44 | 14.02 | 1.7 | 29% |
| 7 | overwrite | 113.3 | 20 | 0 | 4,158 | 0 | 0 | 0 | 22.01 | 27.06 | 1.2 | 22% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 95.4 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.23 | 17.06 | 75.2 | 19% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 40.6 | 123 | 6 | 0 | 343 | 0 | 0 | 1.28 | 2.39 | 1.9 | 8% |
| 10 | collect | 20.5 | 123 | 6 | 0 | 1 | 0 | 0 | 0.55 | 2.74 | 4.9 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 17.7 | 5 | 0 | 133 | 169 | 1,344 | 51 | 14.27 | 14.82 | 1.0 | 3% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 14.1 | 123 | 6 | 0 | 6 | 0 | 0 | 0.42 | 1.14 | 2.7 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 14.9 | 13 | 0 | 343 | 1 | 0 | 0 | 3.72 | 4.21 | 1.1 | 2% |
| 89 | $anonfun$withThreadLocalCaptured$2 | 10.0 | 123 | 6 | 0 | 0 | 0 | 0 | 0.30 | 0.87 | 2.9 | 2% |
| 23 | overwrite | 10.5 | 5 | 0 | 169 | 0 | 0 | 0 | 8.31 | 8.70 | 1.0 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 8.9 | 9 | 0 | 0 | 106 | 0 | 0 | 3.19 | 6.09 | 1.9 | 2% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 5.3 | 122 | 54 | 0 | 27 | 0 | 0 | 0.15 | 0.69 | 4.7 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

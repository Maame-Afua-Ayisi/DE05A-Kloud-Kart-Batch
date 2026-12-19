Application `local-1797437530286` (kk-rebuild-full), wall 881.7 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 226.3 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 13.50 | 18.62 | 1.4 | 28% |
| 7 | overwrite | 209.1 | 20 | 0 | 4,158 | 0 | 0 | 0 | 40.82 | 48.63 | 1.2 | 25% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 154.0 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.35 | 28.60 | 80.6 | 19% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 60.8 | 123 | 6 | 0 | 343 | 0 | 0 | 1.81 | 5.35 | 3.0 | 7% |
| 10 | collect | 29.9 | 123 | 6 | 0 | 1 | 0 | 0 | 0.87 | 3.40 | 3.9 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 30.4 | 5 | 0 | 133 | 169 | 1,344 | 51 | 25.76 | 26.00 | 1.0 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 24.0 | 13 | 0 | 343 | 1 | 0 | 0 | 6.03 | 7.37 | 1.2 | 2% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 20.6 | 123 | 6 | 0 | 6 | 0 | 0 | 0.56 | 2.08 | 3.7 | 2% |
| 90 | $anonfun$withThreadLocalCaptured$2 | 14.8 | 123 | 6 | 0 | 0 | 0 | 0 | 0.42 | 1.46 | 3.5 | 2% |
| 23 | overwrite | 14.6 | 5 | 0 | 169 | 0 | 0 | 0 | 12.40 | 12.95 | 1.0 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 11.7 | 9 | 0 | 0 | 106 | 0 | 0 | 4.51 | 8.10 | 1.8 | 1% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 13.9 | 8 | 0 | 0 | 66 | 0 | 0 | 5.17 | 8.54 | 1.7 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

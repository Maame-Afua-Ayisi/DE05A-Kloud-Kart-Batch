Application `local-1797494858688` (kk-rebuild-full), wall 1,146.3 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 291.8 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 17.43 | 24.76 | 1.4 | 27% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 253.1 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.72 | 52.62 | 72.8 | 24% |
| 7 | overwrite | 245.8 | 20 | 0 | 4,158 | 0 | 0 | 0 | 47.82 | 59.52 | 1.2 | 22% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 71.0 | 123 | 6 | 0 | 343 | 0 | 0 | 2.19 | 5.48 | 2.5 | 7% |
| 10 | collect | 43.2 | 123 | 6 | 0 | 1 | 0 | 0 | 1.23 | 4.19 | 3.4 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 37.4 | 5 | 0 | 133 | 169 | 1,344 | 51 | 31.38 | 31.76 | 1.0 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 26.3 | 13 | 0 | 343 | 1 | 0 | 0 | 6.40 | 7.95 | 1.2 | 2% |
| 89 | $anonfun$withThreadLocalCaptured$2 | 19.9 | 123 | 6 | 0 | 6 | 0 | 0 | 0.57 | 1.92 | 3.4 | 2% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 20.4 | 123 | 6 | 0 | 0 | 0 | 0 | 0.49 | 3.57 | 7.2 | 2% |
| 23 | overwrite | 18.7 | 5 | 0 | 169 | 0 | 0 | 0 | 16.03 | 16.39 | 1.0 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 15.2 | 9 | 0 | 0 | 106 | 0 | 0 | 5.43 | 10.51 | 1.9 | 1% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 12.1 | 122 | 54 | 0 | 27 | 0 | 0 | 0.33 | 1.27 | 3.9 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

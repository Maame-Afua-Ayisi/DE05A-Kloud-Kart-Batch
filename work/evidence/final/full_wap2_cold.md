Application `local-1797245086233` (kk-rebuild-full), wall 494.4 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 126.4 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.54 | 12.29 | 1.6 | 28% |
| 7 | overwrite | 112.5 | 20 | 0 | 4,158 | 0 | 0 | 0 | 22.11 | 25.64 | 1.2 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 87.0 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.21 | 15.79 | 74.5 | 19% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 35.3 | 123 | 6 | 0 | 343 | 0 | 0 | 1.10 | 2.50 | 2.3 | 8% |
| 10 | collect | 18.9 | 123 | 6 | 0 | 1 | 0 | 0 | 0.55 | 1.97 | 3.6 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 15.0 | 5 | 0 | 133 | 169 | 1,344 | 51 | 11.65 | 11.72 | 1.0 | 3% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 12.5 | 123 | 6 | 0 | 6 | 0 | 0 | 0.36 | 1.05 | 2.9 | 3% |
| 91 | $anonfun$withThreadLocalCaptured$2 | 11.1 | 123 | 6 | 0 | 0 | 0 | 0 | 0.31 | 1.03 | 3.3 | 2% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 11.9 | 13 | 0 | 343 | 1 | 0 | 0 | 3.06 | 3.62 | 1.2 | 2% |
| 23 | overwrite | 9.8 | 5 | 0 | 169 | 0 | 0 | 0 | 7.87 | 8.21 | 1.0 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 6.7 | 9 | 0 | 0 | 106 | 0 | 0 | 2.00 | 4.93 | 2.5 | 1% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 4.6 | 122 | 54 | 0 | 27 | 0 | 0 | 0.12 | 0.59 | 4.7 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

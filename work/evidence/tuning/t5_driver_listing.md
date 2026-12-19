Application `local-1797187224701` (kk-rebuild-full), wall 545.4 s, 65 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | collect | 114.0 | 303 | 23 | 0 | 1 | 0 | 0 | 0.23 | 29.67 | 128.4 | 22% |
| 10 | $anonfun$withThreadLocalCaptured$2 | 113.0 | 64 | 0 | 7,389 | 8,461 | 0 | 0 | 6.87 | 10.28 | 1.5 | 22% |
| 13 | overwrite | 102.7 | 31 | 0 | 8,461 | 0 | 0 | 0 | 13.21 | 18.48 | 1.4 | 20% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 73.7 | 303 | 23 | 0 | 7,389 | 0 | 0 | 0.17 | 14.19 | 81.1 | 14% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 28.7 | 123 | 6 | 0 | 685 | 0 | 0 | 0.89 | 1.65 | 1.9 | 5% |
| 24 | $anonfun$withThreadLocalCaptured$2 | 12.4 | 5 | 0 | 233 | 343 | 1,344 | 106 | 10.92 | 11.14 | 1.0 | 2% |
| 69 | $anonfun$withThreadLocalCaptured$2 | 10.1 | 123 | 6 | 0 | 15 | 0 | 0 | 0.28 | 0.96 | 3.5 | 2% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 10.8 | 13 | 0 | 685 | 2 | 0 | 0 | 2.90 | 3.43 | 1.2 | 2% |
| 16 | collect | 8.9 | 9 | 0 | 0 | 0 | 0 | 0 | 3.95 | 4.96 | 1.3 | 2% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 8.4 | 122 | 54 | 0 | 37 | 0 | 0 | 0.15 | 1.44 | 9.9 | 2% |
| 74 | $anonfun$withThreadLocalCaptured$2 | 8.0 | 123 | 6 | 0 | 0 | 0 | 0 | 0.23 | 0.64 | 2.7 | 2% |
| 28 | overwrite | 8.1 | 5 | 0 | 343 | 0 | 0 | 0 | 6.31 | 6.50 | 1.0 | 1% |

Totals over all stages: input 119 MiB, shuffle read 17,265 MiB, shuffle write 17,265 MiB, spill memory 1,344 MiB, spill disk 106 MiB.

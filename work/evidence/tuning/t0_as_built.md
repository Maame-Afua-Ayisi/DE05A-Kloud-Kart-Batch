Application `local-1797182815207` (kk-rebuild-full), wall 573.9 s, 66 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | collect | 114.1 | 303 | 23 | 0 | 4 | 0 | 0 | 0.24 | 24.76 | 102.3 | 22% |
| 11 | $anonfun$withThreadLocalCaptured$2 | 109.2 | 64 | 0 | 7,389 | 8,461 | 0 | 0 | 6.60 | 10.17 | 1.5 | 21% |
| 14 | overwrite | 102.7 | 31 | 0 | 8,461 | 0 | 0 | 0 | 12.99 | 17.49 | 1.3 | 19% |
| 9 | $anonfun$withThreadLocalCaptured$2 | 66.3 | 303 | 23 | 0 | 7,389 | 0 | 0 | 0.16 | 11.91 | 76.4 | 13% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 29.2 | 123 | 6 | 0 | 685 | 0 | 0 | 0.91 | 1.82 | 2.0 | 5% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 28.9 | 6 | 0 | 685 | 1 | 3,908 | 329 | 22.65 | 23.10 | 1.0 | 5% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 12.6 | 5 | 0 | 233 | 343 | 1,344 | 106 | 11.04 | 11.23 | 1.0 | 2% |
| 17 | collect | 9.1 | 9 | 0 | 0 | 0 | 0 | 0 | 4.10 | 5.14 | 1.3 | 2% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 9.0 | 123 | 6 | 0 | 15 | 0 | 0 | 0.25 | 0.96 | 3.8 | 2% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 8.6 | 123 | 6 | 0 | 0 | 0 | 0 | 0.24 | 0.68 | 2.8 | 2% |
| 29 | overwrite | 8.7 | 5 | 0 | 343 | 0 | 0 | 0 | 6.81 | 7.38 | 1.1 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 5.6 | 9 | 0 | 0 | 196 | 0 | 0 | 2.09 | 3.60 | 1.7 | 1% |

Totals over all stages: input 119 MiB, shuffle read 17,268 MiB, shuffle write 17,268 MiB, spill memory 5,252 MiB, spill disk 436 MiB.

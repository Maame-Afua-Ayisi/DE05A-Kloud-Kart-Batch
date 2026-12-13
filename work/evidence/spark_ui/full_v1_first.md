Application `local-1797174689839` (kk-rebuild-full), wall 698.3 s, 65 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11 | $anonfun$withThreadLocalCaptured$2 | 148.2 | 64 | 0 | 7,389 | 8,461 | 0 | 0 | 9.21 | 11.59 | 1.3 | 23% |
| 5 | collect | 141.3 | 303 | 23 | 0 | 4 | 0 | 0 | 0.32 | 29.91 | 92.6 | 22% |
| 14 | overwrite | 107.7 | 26 | 0 | 8,461 | 0 | 0 | 0 | 16.98 | 23.36 | 1.4 | 16% |
| 9 | $anonfun$withThreadLocalCaptured$2 | 87.0 | 303 | 23 | 0 | 7,389 | 0 | 0 | 0.21 | 15.18 | 71.6 | 14% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 38.1 | 8 | 0 | 930 | 1 | 6,279 | 524 | 17.97 | 20.37 | 1.1 | 6% |
| 37 | $anonfun$withThreadLocalCaptured$2 | 34.8 | 36 | 0 | 0 | 930 | 0 | 0 | 3.44 | 6.82 | 2.0 | 5% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 13.3 | 5 | 0 | 239 | 340 | 1,344 | 106 | 11.65 | 12.12 | 1.0 | 2% |
| 17 | collect | 12.1 | 9 | 0 | 0 | 0 | 0 | 0 | 5.56 | 7.18 | 1.3 | 2% |
| 68 | $anonfun$withThreadLocalCaptured$2 | 10.5 | 36 | 0 | 0 | 23 | 0 | 0 | 0.92 | 2.80 | 3.1 | 2% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 9.2 | 36 | 0 | 0 | 0 | 0 | 0 | 0.82 | 2.51 | 3.1 | 1% |
| 29 | overwrite | 8.7 | 5 | 0 | 340 | 0 | 0 | 0 | 6.94 | 7.25 | 1.0 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 6.7 | 9 | 0 | 0 | 196 | 0 | 0 | 2.10 | 4.79 | 2.3 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 5.7 | 36 | 3 | 0 | 44 | 0 | 0 | 0.41 | 2.11 | 5.2 | 1% |
| 36 | $anonfun$withThreadLocalCaptured$2 | 4.2 | 8 | 0 | 0 | 126 | 0 | 0 | 1.89 | 2.39 | 1.3 | 1% |

Totals over all stages: input 50 MiB, shuffle read 17,523 MiB, shuffle write 17,523 MiB, spill memory 7,623 MiB, spill disk 630 MiB.

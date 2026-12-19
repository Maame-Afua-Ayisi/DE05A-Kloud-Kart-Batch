Application `local-1797185446277` (kk-rebuild-full), wall 573.1 s, 66 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11 | $anonfun$withThreadLocalCaptured$2 | 114.1 | 64 | 0 | 7,389 | 8,461 | 0 | 0 | 6.91 | 10.32 | 1.5 | 22% |
| 14 | overwrite | 101.7 | 31 | 0 | 8,461 | 0 | 0 | 0 | 12.93 | 16.95 | 1.3 | 20% |
| 5 | collect | 97.3 | 303 | 23 | 0 | 1 | 0 | 0 | 0.20 | 21.59 | 105.8 | 19% |
| 9 | $anonfun$withThreadLocalCaptured$2 | 64.0 | 303 | 23 | 0 | 7,389 | 0 | 0 | 0.15 | 11.03 | 74.0 | 13% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 44.2 | 6 | 0 | 685 | 1 | 5,670 | 479 | 23.46 | 25.87 | 1.1 | 7% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 29.8 | 123 | 6 | 0 | 685 | 0 | 0 | 0.92 | 2.16 | 2.3 | 6% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 12.0 | 5 | 0 | 233 | 343 | 1,344 | 106 | 10.42 | 10.60 | 1.0 | 2% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 9.7 | 123 | 6 | 0 | 0 | 0 | 0 | 0.26 | 0.82 | 3.1 | 2% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 9.1 | 123 | 6 | 0 | 15 | 0 | 0 | 0.25 | 0.98 | 3.9 | 2% |
| 17 | collect | 8.3 | 9 | 0 | 0 | 0 | 0 | 0 | 3.63 | 4.94 | 1.4 | 2% |
| 29 | overwrite | 7.8 | 5 | 0 | 343 | 0 | 0 | 0 | 5.97 | 6.55 | 1.1 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 6.7 | 9 | 0 | 0 | 196 | 0 | 0 | 2.74 | 4.44 | 1.6 | 1% |

Totals over all stages: input 119 MiB, shuffle read 17,265 MiB, shuffle write 17,265 MiB, spill memory 7,014 MiB, spill disk 586 MiB.

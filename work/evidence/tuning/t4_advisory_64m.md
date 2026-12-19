Application `local-1797186041269` (kk-rebuild-full), wall 575.9 s, 66 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11 | $anonfun$withThreadLocalCaptured$2 | 126.3 | 64 | 0 | 7,389 | 8,461 | 0 | 0 | 7.65 | 11.79 | 1.5 | 25% |
| 14 | overwrite | 108.2 | 31 | 0 | 8,461 | 0 | 0 | 0 | 13.85 | 19.17 | 1.4 | 21% |
| 5 | collect | 102.8 | 303 | 23 | 0 | 1 | 0 | 0 | 0.23 | 23.07 | 102.1 | 20% |
| 9 | $anonfun$withThreadLocalCaptured$2 | 71.2 | 303 | 23 | 0 | 7,389 | 0 | 0 | 0.17 | 12.52 | 72.4 | 14% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 29.3 | 123 | 6 | 0 | 685 | 0 | 0 | 0.88 | 2.21 | 2.5 | 6% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 12.5 | 5 | 0 | 233 | 343 | 1,344 | 106 | 11.00 | 11.29 | 1.0 | 2% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 10.4 | 123 | 6 | 0 | 15 | 0 | 0 | 0.27 | 1.01 | 3.7 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 11.8 | 13 | 0 | 685 | 2 | 0 | 0 | 2.90 | 3.37 | 1.2 | 2% |
| 75 | $anonfun$withThreadLocalCaptured$2 | 8.6 | 123 | 6 | 0 | 0 | 0 | 0 | 0.25 | 1.06 | 4.2 | 2% |
| 29 | overwrite | 8.7 | 5 | 0 | 343 | 0 | 0 | 0 | 6.62 | 6.75 | 1.0 | 1% |
| 17 | collect | 7.4 | 9 | 0 | 0 | 0 | 0 | 0 | 3.27 | 4.54 | 1.4 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 7.5 | 9 | 0 | 0 | 196 | 0 | 0 | 2.20 | 5.38 | 2.4 | 1% |

Totals over all stages: input 119 MiB, shuffle read 17,265 MiB, shuffle write 17,265 MiB, spill memory 1,344 MiB, spill disk 106 MiB.

Application `local-1797183438395` (kk-rebuild-full), wall 596.8 s, 66 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | collect | 116.2 | 303 | 23 | 0 | 4 | 0 | 0 | 0.24 | 25.20 | 105.4 | 22% |
| 11 | $anonfun$withThreadLocalCaptured$2 | 114.8 | 200 | 0 | 7,447 | 8,524 | 0 | 0 | 2.19 | 4.35 | 2.0 | 21% |
| 14 | overwrite | 115.8 | 26 | 0 | 8,524 | 0 | 0 | 0 | 17.93 | 20.33 | 1.1 | 21% |
| 9 | $anonfun$withThreadLocalCaptured$2 | 78.5 | 303 | 23 | 0 | 7,447 | 0 | 0 | 0.20 | 14.06 | 70.0 | 15% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 32.2 | 188 | 6 | 0 | 714 | 0 | 0 | 0.64 | 1.22 | 1.9 | 6% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 11.3 | 5 | 0 | 241 | 343 | 1,536 | 136 | 10.86 | 11.33 | 1.0 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 10.7 | 12 | 0 | 714 | 2 | 0 | 0 | 3.39 | 4.04 | 1.2 | 2% |
| 17 | collect | 10.3 | 9 | 0 | 0 | 0 | 0 | 0 | 4.22 | 6.44 | 1.5 | 2% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 9.6 | 188 | 6 | 0 | 17 | 0 | 0 | 0.16 | 0.86 | 5.5 | 2% |
| 74 | $anonfun$withThreadLocalCaptured$2 | 9.0 | 188 | 6 | 0 | 0 | 0 | 0 | 0.16 | 0.81 | 5.1 | 2% |
| 29 | overwrite | 7.3 | 5 | 0 | 343 | 0 | 0 | 0 | 5.58 | 6.12 | 1.1 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 6.4 | 187 | 54 | 0 | 43 | 0 | 0 | 0.12 | 0.70 | 6.1 | 1% |

Totals over all stages: input 119 MiB, shuffle read 17,437 MiB, shuffle write 17,437 MiB, spill memory 1,536 MiB, spill disk 136 MiB.

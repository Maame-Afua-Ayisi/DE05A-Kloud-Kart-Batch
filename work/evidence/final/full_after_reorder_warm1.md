Application `local-1797235080771` (kk-rebuild-full), wall 517.6 s, 68 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 103.4 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 6.29 | 9.20 | 1.5 | 21% |
| 17 | overwrite | 97.5 | 20 | 0 | 4,158 | 0 | 0 | 0 | 19.49 | 22.27 | 1.1 | 20% |
| 2 | collect | 84.6 | 303 | 23 | 0 | 0 | 0 | 0 | 0.19 | 18.95 | 97.7 | 17% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 81.5 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.17 | 14.48 | 82.8 | 17% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 29.8 | 123 | 6 | 0 | 343 | 0 | 0 | 0.93 | 1.95 | 2.1 | 6% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 17.8 | 123 | 6 | 0 | 6 | 0 | 0 | 0.54 | 1.31 | 2.4 | 4% |
| 75 | $anonfun$withThreadLocalCaptured$2 | 12.6 | 123 | 6 | 0 | 0 | 0 | 0 | 0.37 | 1.04 | 2.8 | 3% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 13.1 | 5 | 0 | 133 | 169 | 1,344 | 51 | 10.15 | 10.49 | 1.0 | 2% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 9.7 | 122 | 54 | 0 | 27 | 0 | 0 | 0.20 | 2.30 | 11.6 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 10.8 | 13 | 0 | 343 | 1 | 0 | 0 | 2.88 | 3.32 | 1.2 | 2% |
| 29 | overwrite | 7.9 | 5 | 0 | 169 | 0 | 0 | 0 | 6.18 | 6.29 | 1.0 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 6.6 | 9 | 0 | 0 | 106 | 0 | 0 | 2.34 | 4.40 | 1.9 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

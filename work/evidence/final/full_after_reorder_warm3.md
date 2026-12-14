Application `local-1797236143706` (kk-rebuild-full), wall 525.4 s, 68 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 105.7 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 6.39 | 9.65 | 1.5 | 22% |
| 17 | overwrite | 107.5 | 20 | 0 | 4,158 | 0 | 0 | 0 | 20.56 | 25.04 | 1.2 | 21% |
| 2 | collect | 83.3 | 303 | 23 | 0 | 0 | 0 | 0 | 0.20 | 19.54 | 99.7 | 17% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 79.4 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.18 | 13.89 | 75.1 | 16% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 32.9 | 123 | 6 | 0 | 343 | 0 | 0 | 1.02 | 2.18 | 2.1 | 6% |
| 76 | $anonfun$withThreadLocalCaptured$2 | 16.6 | 123 | 6 | 0 | 0 | 0 | 0 | 0.50 | 1.10 | 2.2 | 3% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 11.3 | 123 | 6 | 0 | 6 | 0 | 0 | 0.34 | 0.89 | 2.6 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 12.7 | 5 | 0 | 133 | 169 | 1,344 | 51 | 10.15 | 10.35 | 1.0 | 2% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 10.9 | 13 | 0 | 343 | 1 | 0 | 0 | 2.89 | 3.19 | 1.1 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 7.2 | 9 | 0 | 0 | 106 | 0 | 0 | 2.67 | 4.79 | 1.8 | 1% |
| 29 | overwrite | 7.6 | 5 | 0 | 169 | 0 | 0 | 0 | 6.08 | 6.33 | 1.0 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 6.7 | 122 | 54 | 0 | 27 | 0 | 0 | 0.13 | 2.69 | 21.3 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

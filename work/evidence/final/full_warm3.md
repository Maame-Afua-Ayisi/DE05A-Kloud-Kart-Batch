Application `local-1797191041371` (kk-rebuild-full), wall 596.2 s, 68 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | $anonfun$withThreadLocalCaptured$2 | 136.8 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 8.31 | 12.77 | 1.5 | 24% |
| 13 | overwrite | 116.1 | 20 | 0 | 4,158 | 0 | 0 | 0 | 22.64 | 27.63 | 1.2 | 20% |
| 4 | collect | 105.2 | 303 | 23 | 0 | 0 | 0 | 0 | 0.23 | 22.77 | 101.2 | 19% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 88.9 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.24 | 15.53 | 63.9 | 16% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 33.2 | 123 | 6 | 0 | 343 | 0 | 0 | 1.03 | 2.23 | 2.2 | 6% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 14.2 | 5 | 0 | 133 | 169 | 1,344 | 51 | 10.68 | 10.72 | 1.0 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 12.2 | 13 | 0 | 343 | 1 | 0 | 0 | 3.02 | 3.48 | 1.2 | 2% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 9.7 | 123 | 6 | 0 | 6 | 0 | 0 | 0.28 | 1.04 | 3.7 | 2% |
| 75 | $anonfun$withThreadLocalCaptured$2 | 9.4 | 123 | 6 | 0 | 0 | 0 | 0 | 0.25 | 1.09 | 4.3 | 2% |
| 16 | collect | 9.4 | 9 | 0 | 0 | 0 | 0 | 0 | 4.03 | 5.38 | 1.3 | 2% |
| 29 | overwrite | 8.2 | 5 | 0 | 169 | 0 | 0 | 0 | 6.31 | 6.90 | 1.1 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 6.7 | 122 | 54 | 0 | 27 | 0 | 0 | 0.16 | 1.18 | 7.5 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

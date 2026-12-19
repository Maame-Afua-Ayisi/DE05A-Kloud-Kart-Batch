Application `local-1797244126718` (kk-rebuild-full), wall 604.8 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 167.3 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 10.13 | 14.27 | 1.4 | 32% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 118.2 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.20 | 23.60 | 115.7 | 23% |
| 7 | overwrite | 108.7 | 20 | 0 | 4,158 | 0 | 0 | 0 | 21.94 | 25.07 | 1.1 | 21% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 32.8 | 123 | 6 | 0 | 343 | 0 | 0 | 1.01 | 2.02 | 2.0 | 6% |
| 10 | collect | 14.8 | 123 | 6 | 0 | 1 | 0 | 0 | 0.39 | 2.35 | 6.0 | 3% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 15.1 | 5 | 0 | 133 | 169 | 1,344 | 51 | 11.39 | 11.82 | 1.0 | 2% |
| 92 | $anonfun$withThreadLocalCaptured$2 | 12.6 | 123 | 6 | 0 | 0 | 0 | 0 | 0.38 | 1.00 | 2.6 | 2% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 11.4 | 123 | 6 | 0 | 6 | 0 | 0 | 0.33 | 0.83 | 2.5 | 2% |
| 47 | $anonfun$withThreadLocalCaptured$2 | 12.1 | 13 | 0 | 343 | 1 | 0 | 0 | 3.14 | 3.75 | 1.2 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 7.5 | 9 | 0 | 0 | 106 | 0 | 0 | 2.79 | 5.16 | 1.8 | 1% |
| 23 | overwrite | 8.1 | 5 | 0 | 169 | 0 | 0 | 0 | 6.19 | 7.01 | 1.1 | 1% |
| 13 | $anonfun$withThreadLocalCaptured$2 | 4.7 | 122 | 54 | 0 | 27 | 0 | 0 | 0.13 | 0.56 | 4.4 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

Application `local-1797250583340` (kk-rebuild-full), wall 594.3 s, 79 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 118.9 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.12 | 11.40 | 1.6 | 21% |
| 2 | collect | 115.2 | 303 | 23 | 0 | 0 | 0 | 0 | 0.28 | 22.05 | 80.2 | 21% |
| 17 | overwrite | 108.4 | 20 | 0 | 4,158 | 0 | 0 | 0 | 21.30 | 24.51 | 1.2 | 19% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 93.8 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.19 | 19.08 | 102.6 | 17% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 35.7 | 123 | 6 | 0 | 343 | 0 | 0 | 1.09 | 2.57 | 2.3 | 6% |
| 85 | $anonfun$withThreadLocalCaptured$2 | 12.5 | 123 | 6 | 0 | 6 | 0 | 0 | 0.36 | 1.11 | 3.0 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 13.9 | 5 | 0 | 133 | 169 | 1,344 | 51 | 10.89 | 11.06 | 1.0 | 2% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 11.7 | 13 | 0 | 343 | 1 | 0 | 0 | 2.88 | 3.96 | 1.4 | 2% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 9.9 | 123 | 6 | 0 | 0 | 0 | 0 | 0.29 | 1.02 | 3.5 | 2% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 8.5 | 122 | 54 | 0 | 27 | 0 | 0 | 0.15 | 2.63 | 17.1 | 1% |
| 29 | overwrite | 8.7 | 5 | 0 | 169 | 0 | 0 | 0 | 7.31 | 7.35 | 1.0 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 7.4 | 9 | 0 | 0 | 106 | 0 | 0 | 2.86 | 4.64 | 1.6 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

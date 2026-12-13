Application `local-1797189088826` (kk-rebuild-full), wall 650.2 s, 68 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | collect | 141.0 | 303 | 23 | 0 | 0 | 0 | 0 | 0.28 | 31.58 | 113.2 | 23% |
| 10 | $anonfun$withThreadLocalCaptured$2 | 140.4 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 8.33 | 12.41 | 1.5 | 23% |
| 13 | overwrite | 120.2 | 20 | 0 | 4,158 | 0 | 0 | 0 | 23.03 | 29.03 | 1.3 | 19% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 89.9 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.19 | 18.12 | 94.9 | 15% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 37.2 | 123 | 6 | 0 | 343 | 0 | 0 | 1.16 | 2.10 | 1.8 | 6% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 15.4 | 5 | 0 | 133 | 169 | 1,344 | 51 | 11.96 | 12.83 | 1.1 | 2% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 10.8 | 123 | 6 | 0 | 6 | 0 | 0 | 0.32 | 0.87 | 2.8 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 12.6 | 13 | 0 | 343 | 1 | 0 | 0 | 3.06 | 3.71 | 1.2 | 2% |
| 74 | $anonfun$withThreadLocalCaptured$2 | 9.2 | 123 | 6 | 0 | 0 | 0 | 0 | 0.25 | 0.91 | 3.6 | 1% |
| 16 | collect | 8.3 | 9 | 0 | 0 | 0 | 0 | 0 | 3.68 | 4.94 | 1.3 | 1% |
| 29 | overwrite | 9.0 | 5 | 0 | 169 | 0 | 0 | 0 | 6.94 | 8.11 | 1.2 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 7.5 | 9 | 0 | 0 | 106 | 0 | 0 | 2.96 | 5.43 | 1.8 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

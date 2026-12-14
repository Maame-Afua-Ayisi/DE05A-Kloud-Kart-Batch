Application `local-1797249439409` (kk-rebuild-full), wall 577.8 s, 79 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 117.8 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.00 | 11.38 | 1.6 | 22% |
| 17 | overwrite | 113.2 | 20 | 0 | 4,158 | 0 | 0 | 0 | 22.78 | 25.02 | 1.1 | 20% |
| 2 | collect | 98.3 | 303 | 23 | 0 | 0 | 0 | 0 | 0.25 | 19.97 | 80.8 | 18% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 89.9 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.19 | 17.19 | 91.5 | 17% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 36.9 | 123 | 6 | 0 | 343 | 0 | 0 | 1.14 | 2.81 | 2.5 | 7% |
| 85 | $anonfun$withThreadLocalCaptured$2 | 12.6 | 123 | 6 | 0 | 6 | 0 | 0 | 0.38 | 1.00 | 2.7 | 2% |
| 91 | $anonfun$withThreadLocalCaptured$2 | 12.1 | 123 | 6 | 0 | 0 | 0 | 0 | 0.35 | 1.08 | 3.1 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 13.5 | 5 | 0 | 133 | 169 | 1,344 | 51 | 10.59 | 10.72 | 1.0 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 13.1 | 13 | 0 | 343 | 1 | 0 | 0 | 3.12 | 4.09 | 1.3 | 2% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 7.6 | 122 | 54 | 0 | 27 | 0 | 0 | 0.15 | 2.17 | 14.1 | 1% |
| 29 | overwrite | 8.0 | 5 | 0 | 169 | 0 | 0 | 0 | 6.44 | 6.79 | 1.1 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 7.0 | 9 | 0 | 0 | 106 | 0 | 0 | 2.56 | 5.09 | 2.0 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

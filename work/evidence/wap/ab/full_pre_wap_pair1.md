Application `local-1797248267810` (kk-rebuild-full), wall 617.5 s, 79 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 126.3 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.57 | 12.64 | 1.7 | 22% |
| 17 | overwrite | 117.3 | 20 | 0 | 4,158 | 0 | 0 | 0 | 23.09 | 27.41 | 1.2 | 20% |
| 2 | collect | 112.0 | 303 | 23 | 0 | 0 | 0 | 0 | 0.26 | 23.54 | 91.9 | 19% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 89.8 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.20 | 17.44 | 89.4 | 16% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 38.4 | 123 | 6 | 0 | 343 | 0 | 0 | 1.20 | 2.25 | 1.9 | 7% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 14.4 | 5 | 0 | 133 | 169 | 1,344 | 51 | 11.44 | 11.85 | 1.0 | 2% |
| 86 | $anonfun$withThreadLocalCaptured$2 | 12.4 | 123 | 6 | 0 | 0 | 0 | 0 | 0.32 | 1.71 | 5.3 | 2% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 12.0 | 123 | 6 | 0 | 6 | 0 | 0 | 0.35 | 1.01 | 2.9 | 2% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 11.5 | 122 | 54 | 0 | 27 | 0 | 0 | 0.29 | 2.34 | 8.1 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 12.8 | 13 | 0 | 343 | 1 | 0 | 0 | 3.20 | 3.98 | 1.2 | 2% |
| 29 | overwrite | 9.1 | 5 | 0 | 169 | 0 | 0 | 0 | 7.24 | 7.67 | 1.1 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 8.3 | 9 | 0 | 0 | 106 | 0 | 0 | 3.21 | 5.89 | 1.8 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

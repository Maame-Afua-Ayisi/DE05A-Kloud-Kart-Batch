Application `local-1797246151226` (kk-rebuild-full), wall 515.1 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 139.8 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 8.52 | 12.62 | 1.5 | 29% |
| 7 | overwrite | 113.3 | 20 | 0 | 4,158 | 0 | 0 | 0 | 22.16 | 24.78 | 1.1 | 23% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 96.2 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.22 | 17.47 | 78.7 | 20% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 33.9 | 123 | 6 | 0 | 343 | 0 | 0 | 1.07 | 2.02 | 1.9 | 7% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 17.2 | 5 | 0 | 133 | 169 | 1,344 | 51 | 13.78 | 13.97 | 1.0 | 3% |
| 10 | collect | 14.6 | 123 | 6 | 0 | 1 | 0 | 0 | 0.38 | 2.94 | 7.8 | 3% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 13.6 | 123 | 6 | 0 | 6 | 0 | 0 | 0.40 | 1.22 | 3.0 | 3% |
| 92 | $anonfun$withThreadLocalCaptured$2 | 10.7 | 123 | 6 | 0 | 0 | 0 | 0 | 0.31 | 1.26 | 4.1 | 2% |
| 47 | $anonfun$withThreadLocalCaptured$2 | 11.3 | 13 | 0 | 343 | 1 | 0 | 0 | 2.94 | 3.27 | 1.1 | 2% |
| 23 | overwrite | 7.7 | 5 | 0 | 169 | 0 | 0 | 0 | 5.96 | 6.10 | 1.0 | 1% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 6.6 | 9 | 0 | 0 | 106 | 0 | 0 | 2.32 | 4.78 | 2.1 | 1% |
| 13 | $anonfun$withThreadLocalCaptured$2 | 4.7 | 122 | 54 | 0 | 27 | 0 | 0 | 0.12 | 0.75 | 6.1 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

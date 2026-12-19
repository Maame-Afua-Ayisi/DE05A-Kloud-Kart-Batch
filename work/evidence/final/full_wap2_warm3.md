Application `local-1797246681615` (kk-rebuild-full), wall 531.9 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 140.6 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 8.47 | 12.85 | 1.5 | 29% |
| 7 | overwrite | 120.5 | 20 | 0 | 4,158 | 0 | 0 | 0 | 23.87 | 28.41 | 1.2 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 91.9 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.21 | 17.44 | 82.3 | 19% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 38.2 | 123 | 6 | 0 | 343 | 0 | 0 | 1.19 | 2.55 | 2.1 | 8% |
| 10 | collect | 19.5 | 123 | 6 | 0 | 1 | 0 | 0 | 0.53 | 2.74 | 5.1 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 15.9 | 5 | 0 | 133 | 169 | 1,344 | 51 | 12.21 | 12.37 | 1.0 | 3% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 13.4 | 123 | 6 | 0 | 6 | 0 | 0 | 0.39 | 1.58 | 4.1 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 14.0 | 13 | 0 | 343 | 1 | 0 | 0 | 3.56 | 4.25 | 1.2 | 2% |
| 90 | $anonfun$withThreadLocalCaptured$2 | 10.2 | 123 | 6 | 0 | 0 | 0 | 0 | 0.29 | 0.83 | 2.9 | 2% |
| 23 | overwrite | 10.0 | 5 | 0 | 169 | 0 | 0 | 0 | 8.07 | 8.43 | 1.0 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 7.3 | 9 | 0 | 0 | 106 | 0 | 0 | 2.42 | 5.10 | 2.1 | 1% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 4.9 | 122 | 54 | 0 | 27 | 0 | 0 | 0.13 | 0.52 | 3.9 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

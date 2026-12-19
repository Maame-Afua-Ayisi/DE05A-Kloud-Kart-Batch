Application `local-1797252572781` (kk-rebuild-full), wall 613.7 s, 79 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 17 | overwrite | 125.6 | 20 | 0 | 4,158 | 0 | 0 | 0 | 24.97 | 27.79 | 1.1 | 21% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 120.2 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.19 | 11.15 | 1.6 | 21% |
| 2 | collect | 103.3 | 303 | 23 | 0 | 0 | 0 | 0 | 0.25 | 21.69 | 85.7 | 18% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 89.8 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.19 | 17.41 | 89.8 | 16% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 42.7 | 123 | 6 | 0 | 343 | 0 | 0 | 1.31 | 2.77 | 2.1 | 7% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 16.1 | 5 | 0 | 133 | 169 | 1,344 | 51 | 13.06 | 13.43 | 1.0 | 2% |
| 85 | $anonfun$withThreadLocalCaptured$2 | 13.7 | 123 | 6 | 0 | 6 | 0 | 0 | 0.38 | 1.22 | 3.2 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 15.0 | 13 | 0 | 343 | 1 | 0 | 0 | 3.69 | 4.48 | 1.2 | 2% |
| 87 | $anonfun$withThreadLocalCaptured$2 | 10.2 | 123 | 6 | 0 | 0 | 0 | 0 | 0.29 | 0.90 | 3.1 | 2% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 9.5 | 122 | 54 | 0 | 27 | 0 | 0 | 0.19 | 2.71 | 14.0 | 2% |
| 29 | overwrite | 9.8 | 5 | 0 | 169 | 0 | 0 | 0 | 7.81 | 8.43 | 1.1 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 8.7 | 9 | 0 | 0 | 106 | 0 | 0 | 3.43 | 5.44 | 1.6 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

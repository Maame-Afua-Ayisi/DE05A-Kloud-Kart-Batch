Application `local-1797245596883` (kk-rebuild-full), wall 537.9 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 137.2 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 8.33 | 13.32 | 1.6 | 28% |
| 7 | overwrite | 123.5 | 20 | 0 | 4,158 | 0 | 0 | 0 | 24.39 | 28.19 | 1.2 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 101.2 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.22 | 17.93 | 80.0 | 20% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 36.5 | 123 | 6 | 0 | 343 | 0 | 0 | 1.15 | 2.47 | 2.1 | 7% |
| 10 | collect | 19.4 | 123 | 6 | 0 | 1 | 0 | 0 | 0.54 | 2.58 | 4.8 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 15.3 | 5 | 0 | 133 | 169 | 1,344 | 51 | 11.88 | 12.08 | 1.0 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 14.6 | 13 | 0 | 343 | 1 | 0 | 0 | 3.48 | 4.41 | 1.3 | 2% |
| 87 | $anonfun$withThreadLocalCaptured$2 | 12.0 | 123 | 6 | 0 | 6 | 0 | 0 | 0.35 | 0.96 | 2.7 | 2% |
| 89 | $anonfun$withThreadLocalCaptured$2 | 10.4 | 123 | 6 | 0 | 0 | 0 | 0 | 0.31 | 0.92 | 3.0 | 2% |
| 23 | overwrite | 10.6 | 5 | 0 | 169 | 0 | 0 | 0 | 8.48 | 8.58 | 1.0 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 7.5 | 9 | 0 | 0 | 106 | 0 | 0 | 3.01 | 5.47 | 1.8 | 1% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 4.8 | 122 | 54 | 0 | 27 | 0 | 0 | 0.13 | 0.53 | 4.1 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

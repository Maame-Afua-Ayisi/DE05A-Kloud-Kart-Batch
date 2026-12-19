Application `local-1797254376465` (kk-rebuild-full), wall 488.1 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 117.7 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.03 | 11.63 | 1.7 | 26% |
| 7 | overwrite | 111.5 | 20 | 0 | 4,158 | 0 | 0 | 0 | 21.68 | 25.95 | 1.2 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 90.9 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.21 | 16.65 | 79.7 | 20% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 35.1 | 123 | 6 | 0 | 343 | 0 | 0 | 1.07 | 2.28 | 2.1 | 8% |
| 10 | collect | 17.8 | 123 | 6 | 0 | 1 | 0 | 0 | 0.49 | 2.17 | 4.4 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 15.2 | 5 | 0 | 133 | 169 | 1,344 | 51 | 11.99 | 12.28 | 1.0 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 13.5 | 13 | 0 | 343 | 1 | 0 | 0 | 3.35 | 4.07 | 1.2 | 2% |
| 87 | $anonfun$withThreadLocalCaptured$2 | 11.0 | 123 | 6 | 0 | 6 | 0 | 0 | 0.33 | 0.98 | 3.0 | 2% |
| 90 | $anonfun$withThreadLocalCaptured$2 | 10.0 | 123 | 6 | 0 | 0 | 0 | 0 | 0.29 | 0.81 | 2.8 | 2% |
| 23 | overwrite | 9.0 | 5 | 0 | 169 | 0 | 0 | 0 | 6.97 | 7.82 | 1.1 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 7.9 | 9 | 0 | 0 | 106 | 0 | 0 | 2.77 | 5.46 | 2.0 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 4.3 | 122 | 54 | 0 | 27 | 0 | 0 | 0.12 | 0.53 | 4.5 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

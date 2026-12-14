Application `local-1797255528593` (kk-rebuild-full), wall 483.6 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | overwrite | 114.4 | 20 | 0 | 4,158 | 0 | 0 | 0 | 22.65 | 26.17 | 1.2 | 25% |
| 4 | $anonfun$withThreadLocalCaptured$2 | 108.5 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 6.54 | 10.45 | 1.6 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 84.4 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.20 | 16.09 | 79.3 | 19% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 39.2 | 123 | 6 | 0 | 343 | 0 | 0 | 1.16 | 2.83 | 2.4 | 9% |
| 90 | $anonfun$withThreadLocalCaptured$2 | 16.5 | 123 | 6 | 0 | 0 | 0 | 0 | 0.51 | 1.02 | 2.0 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 16.5 | 5 | 0 | 133 | 169 | 1,344 | 51 | 12.91 | 13.20 | 1.0 | 3% |
| 10 | collect | 13.9 | 123 | 6 | 0 | 1 | 0 | 0 | 0.36 | 2.32 | 6.4 | 3% |
| 87 | $anonfun$withThreadLocalCaptured$2 | 13.9 | 123 | 6 | 0 | 6 | 0 | 0 | 0.41 | 1.13 | 2.8 | 3% |
| 47 | $anonfun$withThreadLocalCaptured$2 | 13.2 | 13 | 0 | 343 | 1 | 0 | 0 | 3.69 | 4.04 | 1.1 | 3% |
| 23 | overwrite | 8.8 | 5 | 0 | 169 | 0 | 0 | 0 | 7.07 | 7.33 | 1.0 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 6.4 | 9 | 0 | 0 | 106 | 0 | 0 | 2.55 | 4.41 | 1.7 | 1% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 4.5 | 122 | 54 | 0 | 27 | 0 | 0 | 0.11 | 0.79 | 7.0 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

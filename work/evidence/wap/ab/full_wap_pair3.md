Application `local-1797251187145` (kk-rebuild-full), wall 503.7 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 125.9 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.48 | 12.67 | 1.7 | 27% |
| 7 | overwrite | 110.4 | 20 | 0 | 4,158 | 0 | 0 | 0 | 21.61 | 24.82 | 1.1 | 23% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 87.4 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.22 | 16.23 | 73.1 | 19% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 38.9 | 123 | 6 | 0 | 343 | 0 | 0 | 1.20 | 2.46 | 2.0 | 8% |
| 10 | collect | 17.7 | 123 | 6 | 0 | 1 | 0 | 0 | 0.45 | 2.68 | 6.0 | 4% |
| 90 | $anonfun$withThreadLocalCaptured$2 | 15.3 | 123 | 6 | 0 | 0 | 0 | 0 | 0.46 | 0.97 | 2.1 | 3% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 16.8 | 5 | 0 | 133 | 169 | 1,344 | 51 | 12.99 | 13.25 | 1.0 | 3% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 11.6 | 123 | 6 | 0 | 6 | 0 | 0 | 0.34 | 1.06 | 3.1 | 2% |
| 47 | $anonfun$withThreadLocalCaptured$2 | 12.5 | 13 | 0 | 343 | 1 | 0 | 0 | 3.43 | 3.87 | 1.1 | 2% |
| 23 | overwrite | 9.9 | 5 | 0 | 169 | 0 | 0 | 0 | 8.15 | 8.53 | 1.0 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 9.0 | 9 | 0 | 0 | 106 | 0 | 0 | 3.22 | 6.15 | 1.9 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 5.0 | 122 | 54 | 0 | 27 | 0 | 0 | 0.13 | 0.66 | 4.9 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

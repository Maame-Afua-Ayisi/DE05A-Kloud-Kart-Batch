Application `local-1797497958665` (kk-rebuild-2025-12), wall 141.2 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 21.3 | 8 | 0 | 245 | 262 | 0 | 0 | 10.90 | 12.70 | 1.2 | 21% |
| 7 | overwrite | 17.9 | 5 | 0 | 262 | 0 | 0 | 0 | 15.69 | 16.12 | 1.0 | 17% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 15.8 | 8 | 15 | 0 | 245 | 0 | 0 | 7.74 | 15.43 | 2.0 | 14% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 6.5 | 4 | 0 | 6 | 11 | 0 | 0 | 6.39 | 6.46 | 1.0 | 6% |
| 90 | collect | 6.6 | 8 | 0 | 0 | 0 | 0 | 0 | 2.96 | 3.41 | 1.2 | 6% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 6.4 | 9 | 0 | 0 | 22 | 0 | 0 | 2.52 | 3.32 | 1.3 | 6% |
| 87 | collect | 7.7 | 8 | 0 | 0 | 1 | 0 | 0 | 2.80 | 4.60 | 1.6 | 6% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 6.7 | 8 | 0 | 0 | 6 | 0 | 0 | 3.22 | 6.06 | 1.9 | 5% |
| 10 | collect | 4.7 | 9 | 0 | 0 | 0 | 0 | 0 | 1.91 | 3.56 | 1.9 | 5% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 3.0 | 9 | 2 | 0 | 2 | 0 | 0 | 1.19 | 1.61 | 1.4 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 2.9 | 5 | 0 | 22 | 0 | 0 | 0 | 2.40 | 2.42 | 1.0 | 2% |
| 0 | append | 2.2 | 4 | 0 | 0 | 0 | 0 | 0 | 1.72 | 2.09 | 1.2 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

Application `local-1797256584773` (kk-rebuild-2025-12), wall 80.4 s, 87 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 9.7 | 8 | 0 | 245 | 262 | 0 | 0 | 5.11 | 5.71 | 1.1 | 18% |
| 2 | collect | 10.6 | 8 | 15 | 0 | 0 | 0 | 0 | 5.74 | 10.33 | 1.8 | 17% |
| 17 | overwrite | 8.0 | 5 | 0 | 262 | 0 | 0 | 0 | 6.08 | 6.51 | 1.1 | 12% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 7.6 | 8 | 15 | 0 | 245 | 0 | 0 | 3.17 | 7.38 | 2.3 | 11% |
| 6 | collect | 3.7 | 8 | 0 | 0 | 0 | 0 | 0 | 2.80 | 3.39 | 1.2 | 6% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.5 | 9 | 0 | 0 | 22 | 0 | 0 | 1.32 | 1.76 | 1.3 | 6% |
| 89 | collect | 3.4 | 8 | 0 | 0 | 0 | 0 | 0 | 1.43 | 2.40 | 1.7 | 5% |
| 85 | collect | 3.3 | 8 | 0 | 0 | 1 | 0 | 0 | 1.41 | 1.59 | 1.1 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 1.9 | 4 | 0 | 6 | 11 | 0 | 0 | 1.80 | 1.82 | 1.0 | 3% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 1.9 | 8 | 0 | 0 | 6 | 0 | 0 | 0.84 | 1.68 | 2.0 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 1.5 | 5 | 0 | 22 | 0 | 0 | 0 | 1.09 | 1.17 | 1.1 | 2% |
| 0 | append | 1.5 | 4 | 0 | 0 | 0 | 0 | 0 | 1.08 | 1.40 | 1.3 | 2% |

Totals over all stages: input 43 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

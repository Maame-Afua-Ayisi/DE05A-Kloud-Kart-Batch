Application `local-1797498135815` (kk-rebuild-2025-12), wall 130.2 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 21.4 | 8 | 0 | 245 | 262 | 0 | 0 | 12.40 | 13.62 | 1.1 | 23% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 19.9 | 8 | 15 | 0 | 245 | 0 | 0 | 9.00 | 19.59 | 2.2 | 18% |
| 7 | overwrite | 16.3 | 5 | 0 | 262 | 0 | 0 | 0 | 14.17 | 14.51 | 1.0 | 16% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 6.2 | 9 | 0 | 0 | 22 | 0 | 0 | 2.30 | 3.84 | 1.7 | 6% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 5.3 | 4 | 0 | 6 | 11 | 0 | 0 | 5.15 | 5.23 | 1.0 | 6% |
| 90 | collect | 6.1 | 8 | 0 | 0 | 0 | 0 | 0 | 2.37 | 3.42 | 1.4 | 5% |
| 88 | collect | 6.0 | 8 | 0 | 0 | 1 | 0 | 0 | 2.24 | 3.39 | 1.5 | 5% |
| 10 | collect | 3.9 | 9 | 0 | 0 | 0 | 0 | 0 | 1.35 | 2.89 | 2.1 | 4% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 3.8 | 8 | 0 | 0 | 6 | 0 | 0 | 1.50 | 3.45 | 2.3 | 3% |
| 0 | append | 2.6 | 4 | 0 | 0 | 0 | 0 | 0 | 1.95 | 2.33 | 1.2 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 2.4 | 5 | 0 | 22 | 0 | 0 | 0 | 2.00 | 2.05 | 1.0 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 1.8 | 9 | 2 | 0 | 2 | 0 | 0 | 0.66 | 0.89 | 1.4 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

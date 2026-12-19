Application `local-1797256846458` (kk-rebuild-2025-12), wall 65.9 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 9.3 | 8 | 0 | 245 | 262 | 0 | 0 | 5.21 | 5.74 | 1.1 | 21% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 9.1 | 8 | 15 | 0 | 245 | 0 | 0 | 4.35 | 8.89 | 2.0 | 17% |
| 7 | overwrite | 7.2 | 5 | 0 | 262 | 0 | 0 | 0 | 5.80 | 5.86 | 1.0 | 14% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 3.2 | 9 | 0 | 0 | 22 | 0 | 0 | 1.30 | 2.00 | 1.5 | 7% |
| 87 | collect | 3.4 | 8 | 0 | 0 | 0 | 0 | 0 | 1.50 | 1.77 | 1.2 | 6% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 2.3 | 4 | 0 | 6 | 11 | 0 | 0 | 2.25 | 2.29 | 1.0 | 5% |
| 89 | collect | 2.5 | 8 | 0 | 0 | 1 | 0 | 0 | 1.15 | 1.44 | 1.3 | 5% |
| 10 | collect | 1.6 | 9 | 0 | 0 | 0 | 0 | 0 | 0.43 | 1.21 | 2.8 | 4% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.33 | 1.62 | 1.2 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 1.2 | 5 | 0 | 22 | 0 | 0 | 0 | 1.04 | 1.09 | 1.0 | 3% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 2.0 | 8 | 0 | 0 | 6 | 0 | 0 | 0.56 | 1.89 | 3.4 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 0.7 | 9 | 2 | 0 | 2 | 0 | 0 | 0.21 | 0.45 | 2.1 | 1% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

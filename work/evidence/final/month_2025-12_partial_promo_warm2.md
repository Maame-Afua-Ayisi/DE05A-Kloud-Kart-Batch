Application `local-1797240470685` (kk-rebuild-2025-12), wall 77.4 s, 87 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 9.3 | 8 | 0 | 245 | 262 | 0 | 0 | 5.03 | 5.37 | 1.1 | 18% |
| 2 | collect | 10.2 | 8 | 15 | 0 | 0 | 0 | 0 | 5.54 | 9.95 | 1.8 | 17% |
| 17 | overwrite | 7.7 | 5 | 0 | 262 | 0 | 0 | 0 | 5.87 | 6.06 | 1.0 | 13% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 7.6 | 8 | 15 | 0 | 245 | 0 | 0 | 3.02 | 7.44 | 2.5 | 12% |
| 6 | collect | 3.3 | 8 | 0 | 0 | 0 | 0 | 0 | 2.56 | 3.16 | 1.2 | 6% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.0 | 9 | 0 | 0 | 22 | 0 | 0 | 1.33 | 1.44 | 1.1 | 5% |
| 88 | collect | 3.2 | 8 | 0 | 0 | 0 | 0 | 0 | 1.23 | 2.14 | 1.7 | 5% |
| 86 | collect | 2.8 | 8 | 0 | 0 | 1 | 0 | 0 | 0.93 | 1.73 | 1.9 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 1.8 | 4 | 0 | 6 | 11 | 0 | 0 | 1.71 | 1.81 | 1.1 | 3% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.23 | 1.57 | 1.3 | 3% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 1.9 | 8 | 0 | 0 | 6 | 0 | 0 | 0.72 | 1.72 | 2.4 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 1.2 | 5 | 0 | 22 | 0 | 0 | 0 | 1.00 | 1.11 | 1.1 | 2% |

Totals over all stages: input 43 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

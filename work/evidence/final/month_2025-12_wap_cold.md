Application `local-1797256056745` (kk-rebuild-2025-12), wall 83.5 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 13.3 | 8 | 0 | 245 | 262 | 0 | 0 | 7.04 | 8.75 | 1.2 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 11.4 | 8 | 15 | 0 | 245 | 0 | 0 | 5.71 | 11.06 | 1.9 | 17% |
| 7 | overwrite | 9.4 | 5 | 0 | 262 | 0 | 0 | 0 | 7.50 | 7.97 | 1.1 | 15% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 3.5 | 9 | 0 | 0 | 22 | 0 | 0 | 1.30 | 1.93 | 1.5 | 6% |
| 87 | collect | 5.0 | 8 | 0 | 0 | 1 | 0 | 0 | 1.75 | 3.04 | 1.7 | 6% |
| 90 | collect | 4.1 | 8 | 0 | 0 | 0 | 0 | 0 | 1.23 | 2.24 | 1.8 | 5% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 2.4 | 4 | 0 | 6 | 11 | 0 | 0 | 2.32 | 2.40 | 1.0 | 4% |
| 10 | collect | 2.2 | 9 | 0 | 0 | 0 | 0 | 0 | 0.70 | 1.70 | 2.4 | 4% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 2.6 | 8 | 0 | 0 | 6 | 0 | 0 | 1.02 | 2.37 | 2.3 | 3% |
| 0 | append | 1.8 | 4 | 0 | 0 | 0 | 0 | 0 | 1.37 | 1.66 | 1.2 | 3% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 1.4 | 9 | 2 | 0 | 2 | 0 | 0 | 0.32 | 0.88 | 2.8 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 1.4 | 5 | 0 | 22 | 0 | 0 | 0 | 1.25 | 1.28 | 1.0 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

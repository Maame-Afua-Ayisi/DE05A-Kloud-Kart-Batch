Application `local-1797240292352` (kk-rebuild-2025-12), wall 80.7 s, 87 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 9.3 | 8 | 0 | 245 | 262 | 0 | 0 | 5.03 | 5.53 | 1.1 | 17% |
| 2 | collect | 9.4 | 8 | 15 | 0 | 0 | 0 | 0 | 5.24 | 9.16 | 1.7 | 15% |
| 17 | overwrite | 7.7 | 5 | 0 | 262 | 0 | 0 | 0 | 5.78 | 6.40 | 1.1 | 12% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 7.7 | 8 | 15 | 0 | 245 | 0 | 0 | 2.90 | 7.53 | 2.6 | 12% |
| 87 | collect | 3.8 | 8 | 0 | 0 | 0 | 0 | 0 | 1.65 | 2.59 | 1.6 | 6% |
| 6 | collect | 3.4 | 8 | 0 | 0 | 0 | 0 | 0 | 2.64 | 3.25 | 1.2 | 6% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.2 | 9 | 0 | 0 | 22 | 0 | 0 | 1.36 | 1.57 | 1.2 | 6% |
| 85 | collect | 3.6 | 8 | 0 | 0 | 1 | 0 | 0 | 1.46 | 1.81 | 1.2 | 5% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 2.0 | 4 | 0 | 6 | 11 | 0 | 0 | 1.88 | 2.01 | 1.1 | 4% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 2.2 | 8 | 0 | 0 | 6 | 0 | 0 | 1.04 | 2.04 | 2.0 | 3% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.35 | 1.62 | 1.2 | 3% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 1.2 | 5 | 0 | 22 | 0 | 0 | 0 | 0.94 | 1.00 | 1.1 | 2% |

Totals over all stages: input 43 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

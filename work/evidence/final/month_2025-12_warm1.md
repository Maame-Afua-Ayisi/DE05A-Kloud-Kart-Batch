Application `local-1797191757993` (kk-rebuild-2025-12), wall 94.5 s, 67 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 70 | $anonfun$withThreadLocalCaptured$2 | 10.9 | 123 | 6 | 0 | 6 | 0 | 0 | 0.31 | 1.13 | 3.7 | 15% |
| 10 | $anonfun$withThreadLocalCaptured$2 | 9.9 | 8 | 0 | 245 | 262 | 0 | 0 | 5.46 | 5.93 | 1.1 | 14% |
| 75 | $anonfun$withThreadLocalCaptured$2 | 9.0 | 123 | 6 | 0 | 0 | 0 | 0 | 0.26 | 1.20 | 4.6 | 12% |
| 4 | collect | 10.0 | 8 | 15 | 0 | 0 | 0 | 0 | 5.15 | 9.63 | 1.9 | 12% |
| 13 | overwrite | 8.5 | 5 | 0 | 262 | 0 | 0 | 0 | 6.47 | 6.67 | 1.0 | 10% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 7.7 | 8 | 15 | 0 | 245 | 0 | 0 | 3.22 | 7.54 | 2.3 | 9% |
| 16 | collect | 4.0 | 8 | 0 | 0 | 0 | 0 | 0 | 3.14 | 3.82 | 1.2 | 5% |
| 37 | $anonfun$withThreadLocalCaptured$2 | 2.8 | 9 | 0 | 0 | 22 | 0 | 0 | 1.15 | 1.54 | 1.3 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 1.9 | 4 | 0 | 6 | 11 | 0 | 0 | 1.85 | 1.90 | 1.0 | 3% |
| 0 | append | 1.8 | 4 | 0 | 0 | 0 | 0 | 0 | 1.37 | 1.68 | 1.2 | 2% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 1.6 | 8 | 0 | 0 | 4 | 0 | 0 | 0.74 | 1.04 | 1.4 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 2.2 | 8 | 0 | 0 | 6 | 0 | 0 | 0.59 | 2.06 | 3.5 | 2% |

Totals over all stages: input 45 MiB, shuffle read 564 MiB, shuffle write 564 MiB, spill memory 0 MiB, spill disk 0 MiB.

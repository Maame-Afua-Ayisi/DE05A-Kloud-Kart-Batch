Application `local-1797191968089` (kk-rebuild-2025-12), wall 91.5 s, 67 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | $anonfun$withThreadLocalCaptured$2 | 9.3 | 8 | 0 | 245 | 262 | 0 | 0 | 5.13 | 5.65 | 1.1 | 14% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 9.6 | 123 | 6 | 0 | 0 | 0 | 0 | 0.26 | 1.61 | 6.3 | 13% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 9.4 | 123 | 6 | 0 | 6 | 0 | 0 | 0.27 | 1.01 | 3.8 | 13% |
| 4 | collect | 9.9 | 8 | 15 | 0 | 0 | 0 | 0 | 5.08 | 9.67 | 1.9 | 12% |
| 13 | overwrite | 7.6 | 5 | 0 | 262 | 0 | 0 | 0 | 5.98 | 6.25 | 1.0 | 10% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 7.3 | 8 | 15 | 0 | 245 | 0 | 0 | 3.01 | 7.20 | 2.4 | 9% |
| 16 | collect | 3.9 | 8 | 0 | 0 | 0 | 0 | 0 | 2.88 | 3.68 | 1.3 | 5% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 3.8 | 9 | 0 | 0 | 22 | 0 | 0 | 1.18 | 1.88 | 1.6 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 1.8 | 4 | 0 | 6 | 11 | 0 | 0 | 1.79 | 1.82 | 1.0 | 3% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.28 | 1.56 | 1.2 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 2.1 | 8 | 0 | 0 | 6 | 0 | 0 | 0.86 | 1.94 | 2.2 | 2% |
| 74 | $anonfun$withThreadLocalCaptured$2 | 1.2 | 9 | 0 | 0 | 4 | 0 | 0 | 0.39 | 0.79 | 2.0 | 2% |

Totals over all stages: input 45 MiB, shuffle read 564 MiB, shuffle write 564 MiB, spill memory 0 MiB, spill disk 0 MiB.

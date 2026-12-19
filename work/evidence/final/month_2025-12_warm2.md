Application `local-1797191861394` (kk-rebuild-2025-12), wall 92.8 s, 67 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 70 | $anonfun$withThreadLocalCaptured$2 | 10.6 | 123 | 6 | 0 | 6 | 0 | 0 | 0.29 | 1.54 | 5.3 | 15% |
| 10 | $anonfun$withThreadLocalCaptured$2 | 9.7 | 8 | 0 | 245 | 262 | 0 | 0 | 5.26 | 5.53 | 1.1 | 14% |
| 4 | collect | 9.6 | 8 | 15 | 0 | 0 | 0 | 0 | 5.04 | 9.32 | 1.9 | 12% |
| 76 | $anonfun$withThreadLocalCaptured$2 | 8.1 | 123 | 6 | 0 | 0 | 0 | 0 | 0.23 | 0.77 | 3.3 | 11% |
| 13 | overwrite | 8.3 | 5 | 0 | 262 | 0 | 0 | 0 | 6.39 | 6.66 | 1.0 | 10% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 7.6 | 8 | 15 | 0 | 245 | 0 | 0 | 3.20 | 7.52 | 2.4 | 9% |
| 16 | collect | 3.9 | 8 | 0 | 0 | 0 | 0 | 0 | 2.75 | 3.68 | 1.3 | 5% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.1 | 9 | 0 | 0 | 22 | 0 | 0 | 1.39 | 1.60 | 1.2 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 2.1 | 4 | 0 | 6 | 11 | 0 | 0 | 2.04 | 2.04 | 1.0 | 3% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.31 | 1.61 | 1.2 | 2% |
| 75 | $anonfun$withThreadLocalCaptured$2 | 1.4 | 9 | 0 | 0 | 1 | 0 | 0 | 0.48 | 0.95 | 2.0 | 2% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 1.3 | 8 | 0 | 0 | 4 | 0 | 0 | 0.65 | 0.88 | 1.4 | 2% |

Totals over all stages: input 45 MiB, shuffle read 564 MiB, shuffle write 564 MiB, spill memory 0 MiB, spill disk 0 MiB.

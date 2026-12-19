Application `local-1797191649696` (kk-rebuild-2025-12), wall 99.1 s, 67 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 71 | $anonfun$withThreadLocalCaptured$2 | 12.7 | 123 | 6 | 0 | 6 | 0 | 0 | 0.34 | 1.24 | 3.6 | 16% |
| 10 | $anonfun$withThreadLocalCaptured$2 | 10.1 | 8 | 0 | 245 | 262 | 0 | 0 | 5.39 | 5.94 | 1.1 | 14% |
| 4 | collect | 10.2 | 8 | 15 | 0 | 0 | 0 | 0 | 5.55 | 9.98 | 1.8 | 12% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 8.7 | 123 | 6 | 0 | 0 | 0 | 0 | 0.24 | 1.08 | 4.5 | 11% |
| 13 | overwrite | 8.2 | 5 | 0 | 262 | 0 | 0 | 0 | 6.31 | 6.72 | 1.1 | 9% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 7.2 | 8 | 15 | 0 | 245 | 0 | 0 | 3.22 | 7.05 | 2.2 | 8% |
| 16 | collect | 3.6 | 8 | 0 | 0 | 0 | 0 | 0 | 2.66 | 3.38 | 1.3 | 5% |
| 37 | $anonfun$withThreadLocalCaptured$2 | 2.9 | 9 | 0 | 0 | 22 | 0 | 0 | 1.20 | 1.72 | 1.4 | 4% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 2.2 | 9 | 0 | 0 | 4 | 0 | 0 | 0.75 | 1.17 | 1.6 | 2% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 1.7 | 4 | 0 | 6 | 11 | 0 | 0 | 1.71 | 1.71 | 1.0 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 2.3 | 8 | 0 | 0 | 6 | 0 | 0 | 0.82 | 2.15 | 2.6 | 2% |
| 0 | append | 1.8 | 4 | 0 | 0 | 0 | 0 | 0 | 1.41 | 1.69 | 1.2 | 2% |

Totals over all stages: input 45 MiB, shuffle read 564 MiB, shuffle write 564 MiB, spill memory 0 MiB, spill disk 0 MiB.

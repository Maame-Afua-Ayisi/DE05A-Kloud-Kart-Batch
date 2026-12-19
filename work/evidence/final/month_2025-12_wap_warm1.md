Application `local-1797256154761` (kk-rebuild-2025-12), wall 79.0 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 12.0 | 8 | 0 | 245 | 262 | 0 | 0 | 6.21 | 7.24 | 1.2 | 23% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 10.8 | 8 | 15 | 0 | 245 | 0 | 0 | 5.28 | 10.52 | 2.0 | 17% |
| 7 | overwrite | 9.8 | 5 | 0 | 262 | 0 | 0 | 0 | 7.62 | 8.07 | 1.1 | 16% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 3.6 | 9 | 0 | 0 | 22 | 0 | 0 | 1.41 | 1.74 | 1.2 | 6% |
| 91 | collect | 3.8 | 8 | 0 | 0 | 0 | 0 | 0 | 1.73 | 2.00 | 1.2 | 5% |
| 10 | collect | 2.5 | 9 | 0 | 0 | 0 | 0 | 0 | 0.56 | 2.06 | 3.7 | 5% |
| 87 | collect | 3.0 | 8 | 0 | 0 | 1 | 0 | 0 | 0.97 | 2.14 | 2.2 | 4% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 2.2 | 4 | 0 | 6 | 11 | 0 | 0 | 2.12 | 2.15 | 1.0 | 4% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.26 | 1.59 | 1.3 | 3% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 2.3 | 8 | 0 | 0 | 6 | 0 | 0 | 0.76 | 2.10 | 2.8 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 1.6 | 5 | 0 | 22 | 0 | 0 | 0 | 1.19 | 1.27 | 1.1 | 2% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 1.1 | 9 | 2 | 0 | 2 | 0 | 0 | 0.27 | 0.72 | 2.7 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

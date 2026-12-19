Application `local-1797256242635` (kk-rebuild-2025-12), wall 74.6 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 10.0 | 8 | 0 | 245 | 262 | 0 | 0 | 5.00 | 6.21 | 1.2 | 20% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 10.4 | 8 | 15 | 0 | 245 | 0 | 0 | 4.79 | 10.07 | 2.1 | 18% |
| 7 | overwrite | 8.7 | 5 | 0 | 262 | 0 | 0 | 0 | 6.86 | 7.10 | 1.0 | 15% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 3.3 | 9 | 0 | 0 | 22 | 0 | 0 | 1.23 | 1.78 | 1.5 | 6% |
| 87 | collect | 3.4 | 8 | 0 | 0 | 0 | 0 | 0 | 1.33 | 1.68 | 1.3 | 6% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 2.6 | 4 | 0 | 6 | 11 | 0 | 0 | 2.53 | 2.58 | 1.0 | 5% |
| 90 | collect | 3.4 | 8 | 0 | 0 | 1 | 0 | 0 | 1.22 | 1.72 | 1.4 | 5% |
| 10 | collect | 2.0 | 9 | 0 | 0 | 0 | 0 | 0 | 0.50 | 1.64 | 3.2 | 4% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.38 | 1.61 | 1.2 | 3% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 2.2 | 8 | 0 | 0 | 6 | 0 | 0 | 0.73 | 1.96 | 2.7 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 1.9 | 5 | 0 | 22 | 0 | 0 | 0 | 1.07 | 1.32 | 1.2 | 3% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 1.1 | 9 | 2 | 0 | 2 | 0 | 0 | 0.24 | 0.67 | 2.8 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

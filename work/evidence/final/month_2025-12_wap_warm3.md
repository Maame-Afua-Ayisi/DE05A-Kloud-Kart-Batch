Application `local-1797256321333` (kk-rebuild-2025-12), wall 77.7 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 10.5 | 8 | 0 | 245 | 262 | 0 | 0 | 5.38 | 6.66 | 1.2 | 20% |
| 1 | $anonfun$withThreadLocalCaptured$2 | 11.3 | 8 | 15 | 0 | 245 | 0 | 0 | 5.47 | 11.02 | 2.0 | 19% |
| 7 | overwrite | 8.2 | 5 | 0 | 262 | 0 | 0 | 0 | 6.28 | 6.84 | 1.1 | 14% |
| 90 | collect | 4.0 | 8 | 0 | 0 | 0 | 0 | 0 | 1.74 | 2.58 | 1.5 | 7% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 3.6 | 9 | 0 | 0 | 22 | 0 | 0 | 1.45 | 1.93 | 1.3 | 6% |
| 87 | collect | 3.4 | 8 | 0 | 0 | 1 | 0 | 0 | 1.48 | 1.85 | 1.2 | 5% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 2.6 | 4 | 0 | 6 | 11 | 0 | 0 | 2.55 | 2.62 | 1.0 | 5% |
| 10 | collect | 1.9 | 9 | 0 | 0 | 0 | 0 | 0 | 0.55 | 1.50 | 2.7 | 4% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 2.7 | 8 | 0 | 0 | 6 | 0 | 0 | 1.02 | 2.46 | 2.4 | 4% |
| 0 | append | 2.0 | 4 | 0 | 0 | 0 | 0 | 0 | 1.45 | 1.86 | 1.3 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 1.2 | 5 | 0 | 22 | 0 | 0 | 0 | 1.08 | 1.09 | 1.0 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 1.0 | 9 | 2 | 0 | 2 | 0 | 0 | 0.42 | 0.56 | 1.3 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

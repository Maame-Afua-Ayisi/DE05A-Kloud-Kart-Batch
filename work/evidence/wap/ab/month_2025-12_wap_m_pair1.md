Application `local-1797256506063` (kk-rebuild-2025-12), wall 70.0 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 9.1 | 8 | 0 | 245 | 262 | 0 | 0 | 4.99 | 5.56 | 1.1 | 20% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 9.3 | 8 | 15 | 0 | 245 | 0 | 0 | 4.31 | 9.02 | 2.1 | 17% |
| 7 | overwrite | 8.2 | 5 | 0 | 262 | 0 | 0 | 0 | 6.10 | 6.29 | 1.0 | 15% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 3.3 | 9 | 0 | 0 | 22 | 0 | 0 | 1.15 | 1.95 | 1.7 | 6% |
| 87 | collect | 3.9 | 8 | 0 | 0 | 1 | 0 | 0 | 1.41 | 2.33 | 1.7 | 6% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 2.7 | 4 | 0 | 6 | 11 | 0 | 0 | 2.68 | 2.71 | 1.0 | 6% |
| 90 | collect | 2.5 | 8 | 0 | 0 | 0 | 0 | 0 | 1.08 | 1.71 | 1.6 | 5% |
| 10 | collect | 1.8 | 9 | 0 | 0 | 0 | 0 | 0 | 0.63 | 1.21 | 1.9 | 4% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 2.3 | 8 | 0 | 0 | 6 | 0 | 0 | 1.11 | 2.17 | 1.9 | 4% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.27 | 1.59 | 1.2 | 3% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 1.1 | 9 | 2 | 0 | 2 | 0 | 0 | 0.42 | 0.73 | 1.8 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 1.1 | 5 | 0 | 22 | 0 | 0 | 0 | 0.97 | 0.98 | 1.0 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

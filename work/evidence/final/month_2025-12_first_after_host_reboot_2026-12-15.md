Application `local-1797322182633` (kk-rebuild-2025-12), wall 124.2 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | $anonfun$withThreadLocalCaptured$2 | 11.6 | 8 | 15 | 0 | 245 | 0 | 0 | 5.15 | 11.42 | 2.2 | 19% |
| 4 | $anonfun$withThreadLocalCaptured$2 | 7.9 | 8 | 0 | 245 | 262 | 0 | 0 | 4.39 | 4.86 | 1.1 | 16% |
| 7 | overwrite | 6.9 | 5 | 0 | 262 | 0 | 0 | 0 | 4.90 | 5.21 | 1.1 | 12% |
| 87 | collect | 7.6 | 8 | 0 | 0 | 1 | 0 | 0 | 3.78 | 4.51 | 1.2 | 11% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 5.3 | 8 | 0 | 0 | 6 | 0 | 0 | 2.14 | 5.12 | 2.4 | 9% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 2.6 | 9 | 0 | 0 | 22 | 0 | 0 | 1.10 | 1.52 | 1.4 | 5% |
| 91 | collect | 2.4 | 8 | 0 | 0 | 0 | 0 | 0 | 1.01 | 1.07 | 1.1 | 4% |
| 0 | append | 2.1 | 4 | 0 | 0 | 0 | 0 | 0 | 1.49 | 1.75 | 1.2 | 3% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 1.6 | 4 | 0 | 6 | 11 | 0 | 0 | 1.57 | 1.62 | 1.0 | 3% |
| 10 | collect | 1.5 | 9 | 0 | 0 | 0 | 0 | 0 | 0.46 | 1.09 | 2.4 | 3% |
| 86 | collect | 3.7 | 2 | 3 | 0 | 0 | 0 | 0 | 3.70 | 3.70 | 1.0 | 2% |
| 13 | $anonfun$withThreadLocalCaptured$2 | 2.2 | 9 | 2 | 0 | 2 | 0 | 0 | 0.30 | 1.60 | 5.3 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

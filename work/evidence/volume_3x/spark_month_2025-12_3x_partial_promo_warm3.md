Application `local-1797241705333` (kk-rebuild-2025-12), wall 166.4 s, 86 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 24.6 | 32 | 0 | 728 | 795 | 0 | 0 | 2.90 | 4.50 | 1.6 | 19% |
| 2 | collect | 23.2 | 16 | 33 | 0 | 0 | 0 | 0 | 5.76 | 15.11 | 2.6 | 16% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 22.2 | 16 | 33 | 0 | 728 | 0 | 0 | 3.39 | 16.91 | 5.0 | 15% |
| 17 | overwrite | 23.3 | 5 | 0 | 795 | 0 | 0 | 0 | 17.70 | 18.36 | 1.0 | 15% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 10.0 | 28 | 0 | 0 | 68 | 0 | 0 | 1.05 | 2.88 | 2.7 | 6% |
| 6 | collect | 8.5 | 16 | 0 | 0 | 0 | 0 | 0 | 2.74 | 4.89 | 1.8 | 6% |
| 86 | collect | 4.6 | 20 | 0 | 0 | 4 | 0 | 0 | 0.69 | 2.07 | 3.0 | 3% |
| 88 | collect | 5.2 | 20 | 0 | 0 | 0 | 0 | 0 | 0.71 | 1.48 | 2.1 | 3% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 3.9 | 4 | 0 | 25 | 32 | 0 | 0 | 3.83 | 3.92 | 1.0 | 3% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 4.4 | 16 | 0 | 0 | 19 | 0 | 0 | 0.65 | 2.86 | 4.4 | 3% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 3.2 | 28 | 2 | 0 | 6 | 0 | 0 | 0.14 | 2.31 | 16.6 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 2.6 | 5 | 0 | 68 | 0 | 0 | 0 | 2.30 | 2.51 | 1.1 | 2% |

Totals over all stages: input 70 MiB, shuffle read 1,665 MiB, shuffle write 1,665 MiB, spill memory 0 MiB, spill disk 0 MiB.

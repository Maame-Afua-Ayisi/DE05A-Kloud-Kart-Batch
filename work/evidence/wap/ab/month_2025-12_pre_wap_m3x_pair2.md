Application `local-1797257267065` (kk-rebuild-2025-12), wall 166.2 s, 86 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 25.3 | 32 | 0 | 728 | 795 | 0 | 0 | 2.82 | 5.25 | 1.9 | 19% |
| 2 | collect | 23.7 | 16 | 33 | 0 | 0 | 0 | 0 | 5.11 | 15.82 | 3.1 | 17% |
| 17 | overwrite | 23.3 | 5 | 0 | 795 | 0 | 0 | 0 | 17.97 | 18.49 | 1.0 | 15% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 21.1 | 16 | 33 | 0 | 728 | 0 | 0 | 3.20 | 15.09 | 4.7 | 14% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 9.8 | 28 | 0 | 0 | 68 | 0 | 0 | 1.12 | 2.87 | 2.6 | 7% |
| 6 | collect | 7.8 | 16 | 0 | 0 | 0 | 0 | 0 | 2.56 | 4.64 | 1.8 | 6% |
| 85 | collect | 4.3 | 20 | 0 | 0 | 4 | 0 | 0 | 0.77 | 1.49 | 1.9 | 3% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 4.9 | 16 | 0 | 0 | 19 | 0 | 0 | 0.80 | 3.47 | 4.3 | 3% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 3.6 | 4 | 0 | 25 | 32 | 0 | 0 | 3.56 | 3.59 | 1.0 | 3% |
| 88 | collect | 4.1 | 20 | 0 | 0 | 0 | 0 | 0 | 0.67 | 1.03 | 1.5 | 2% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 2.9 | 28 | 2 | 0 | 6 | 0 | 0 | 0.19 | 1.83 | 9.7 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 3.7 | 5 | 0 | 68 | 0 | 0 | 0 | 2.48 | 2.53 | 1.0 | 2% |

Totals over all stages: input 70 MiB, shuffle read 1,665 MiB, shuffle write 1,665 MiB, spill memory 0 MiB, spill disk 0 MiB.

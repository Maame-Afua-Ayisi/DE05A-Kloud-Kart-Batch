Application `local-1797256925947` (kk-rebuild-2025-12), wall 182.7 s, 86 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 23.3 | 32 | 0 | 728 | 795 | 0 | 0 | 2.69 | 4.67 | 1.7 | 16% |
| 2 | collect | 24.0 | 16 | 33 | 0 | 0 | 0 | 0 | 4.86 | 15.86 | 3.3 | 15% |
| 17 | overwrite | 22.2 | 5 | 0 | 795 | 0 | 0 | 0 | 16.99 | 17.48 | 1.0 | 13% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 19.7 | 16 | 33 | 0 | 728 | 0 | 0 | 2.70 | 14.48 | 5.4 | 12% |
| 85 | collect | 15.7 | 20 | 0 | 0 | 4 | 0 | 0 | 2.63 | 5.39 | 2.0 | 9% |
| 6 | collect | 10.7 | 16 | 0 | 0 | 0 | 0 | 0 | 2.46 | 7.51 | 3.1 | 8% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 9.6 | 28 | 0 | 0 | 68 | 0 | 0 | 1.01 | 2.62 | 2.6 | 6% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 6.2 | 28 | 2 | 0 | 6 | 0 | 0 | 0.12 | 4.56 | 38.6 | 4% |
| 89 | collect | 5.6 | 20 | 0 | 0 | 0 | 0 | 0 | 0.92 | 2.36 | 2.6 | 3% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 4.2 | 16 | 0 | 0 | 19 | 0 | 0 | 0.69 | 3.48 | 5.0 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 3.3 | 4 | 0 | 25 | 32 | 0 | 0 | 3.06 | 3.23 | 1.1 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 2.4 | 5 | 0 | 68 | 0 | 0 | 0 | 2.21 | 2.28 | 1.0 | 2% |

Totals over all stages: input 70 MiB, shuffle read 1,665 MiB, shuffle write 1,665 MiB, spill memory 0 MiB, spill disk 0 MiB.

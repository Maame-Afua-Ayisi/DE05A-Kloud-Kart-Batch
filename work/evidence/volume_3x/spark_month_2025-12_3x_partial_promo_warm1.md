Application `local-1797241362321` (kk-rebuild-2025-12), wall 156.4 s, 86 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 23.3 | 32 | 0 | 728 | 795 | 0 | 0 | 2.65 | 4.58 | 1.7 | 19% |
| 2 | collect | 22.0 | 16 | 33 | 0 | 0 | 0 | 0 | 5.40 | 14.14 | 2.6 | 16% |
| 17 | overwrite | 22.7 | 5 | 0 | 795 | 0 | 0 | 0 | 18.32 | 19.01 | 1.0 | 16% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 19.7 | 16 | 33 | 0 | 728 | 0 | 0 | 3.11 | 14.34 | 4.6 | 14% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 8.4 | 28 | 0 | 0 | 68 | 0 | 0 | 1.02 | 2.37 | 2.3 | 6% |
| 6 | collect | 7.7 | 16 | 0 | 0 | 0 | 0 | 0 | 2.87 | 4.22 | 1.5 | 6% |
| 89 | collect | 4.8 | 20 | 0 | 0 | 0 | 0 | 0 | 0.84 | 2.04 | 2.4 | 4% |
| 86 | collect | 4.7 | 20 | 0 | 0 | 4 | 0 | 0 | 0.69 | 2.20 | 3.2 | 3% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 3.6 | 4 | 0 | 25 | 32 | 0 | 0 | 3.50 | 3.61 | 1.0 | 3% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 2.9 | 28 | 2 | 0 | 6 | 0 | 0 | 0.12 | 2.14 | 17.2 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 3.9 | 16 | 0 | 0 | 19 | 0 | 0 | 0.54 | 2.56 | 4.7 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 3.4 | 5 | 0 | 68 | 0 | 0 | 0 | 2.29 | 2.43 | 1.1 | 2% |

Totals over all stages: input 70 MiB, shuffle read 1,665 MiB, shuffle write 1,665 MiB, spill memory 0 MiB, spill disk 0 MiB.

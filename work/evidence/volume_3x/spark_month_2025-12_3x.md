Application `local-1797196378428` (kk-rebuild-2025-12), wall 217.6 s, 66 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 74 | $anonfun$withThreadLocalCaptured$2 | 35.5 | 69 | 7 | 0 | 0 | 0 | 0 | 2.10 | 2.92 | 1.4 | 19% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 28.3 | 69 | 7 | 0 | 24 | 0 | 0 | 1.50 | 3.14 | 2.1 | 15% |
| 10 | $anonfun$withThreadLocalCaptured$2 | 25.9 | 32 | 0 | 728 | 795 | 0 | 0 | 3.03 | 4.61 | 1.5 | 14% |
| 4 | collect | 23.2 | 16 | 33 | 0 | 0 | 0 | 0 | 4.99 | 15.82 | 3.2 | 11% |
| 13 | overwrite | 22.9 | 5 | 0 | 795 | 0 | 0 | 0 | 17.33 | 17.96 | 1.0 | 10% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 19.1 | 16 | 33 | 0 | 728 | 0 | 0 | 2.90 | 13.71 | 4.7 | 9% |
| 16 | collect | 9.0 | 16 | 0 | 0 | 0 | 0 | 0 | 3.05 | 5.17 | 1.7 | 5% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 7.6 | 28 | 0 | 0 | 68 | 0 | 0 | 0.90 | 1.96 | 2.2 | 4% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 4.8 | 16 | 0 | 0 | 19 | 0 | 0 | 0.49 | 3.60 | 7.3 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 3.5 | 4 | 0 | 25 | 32 | 0 | 0 | 3.34 | 3.52 | 1.1 | 2% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 3.0 | 24 | 0 | 0 | 12 | 0 | 0 | 0.39 | 1.13 | 2.9 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 3.2 | 5 | 0 | 68 | 0 | 0 | 0 | 2.32 | 2.40 | 1.0 | 1% |

Totals over all stages: input 84 MiB, shuffle read 1,699 MiB, shuffle write 1,699 MiB, spill memory 0 MiB, spill disk 0 MiB.

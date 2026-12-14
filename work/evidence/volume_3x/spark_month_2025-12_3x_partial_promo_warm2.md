Application `local-1797241533206` (kk-rebuild-2025-12), wall 157.1 s, 86 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 24.8 | 32 | 0 | 728 | 795 | 0 | 0 | 2.83 | 4.54 | 1.6 | 19% |
| 17 | overwrite | 22.7 | 5 | 0 | 795 | 0 | 0 | 0 | 18.36 | 18.77 | 1.0 | 16% |
| 2 | collect | 21.1 | 16 | 33 | 0 | 0 | 0 | 0 | 5.01 | 14.27 | 2.9 | 16% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 19.7 | 16 | 33 | 0 | 728 | 0 | 0 | 2.92 | 14.41 | 4.9 | 14% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 10.0 | 28 | 0 | 0 | 68 | 0 | 0 | 1.11 | 2.71 | 2.4 | 7% |
| 6 | collect | 7.0 | 16 | 0 | 0 | 0 | 0 | 0 | 2.59 | 3.86 | 1.5 | 5% |
| 85 | collect | 4.4 | 20 | 0 | 0 | 4 | 0 | 0 | 0.68 | 1.71 | 2.5 | 3% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 3.8 | 4 | 0 | 25 | 32 | 0 | 0 | 3.73 | 3.79 | 1.0 | 3% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 4.7 | 16 | 0 | 0 | 19 | 0 | 0 | 0.91 | 3.11 | 3.4 | 3% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 3.5 | 28 | 2 | 0 | 6 | 0 | 0 | 0.12 | 2.62 | 22.2 | 3% |
| 89 | collect | 3.6 | 20 | 0 | 0 | 0 | 0 | 0 | 0.69 | 1.02 | 1.5 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 2.3 | 5 | 0 | 68 | 0 | 0 | 0 | 2.07 | 2.09 | 1.0 | 2% |

Totals over all stages: input 70 MiB, shuffle read 1,665 MiB, shuffle write 1,665 MiB, spill memory 0 MiB, spill disk 0 MiB.

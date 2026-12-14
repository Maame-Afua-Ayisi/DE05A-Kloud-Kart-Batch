Application `local-1797241166965` (kk-rebuild-2025-12), wall 185.6 s, 86 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | collect | 27.5 | 16 | 33 | 0 | 0 | 0 | 0 | 4.92 | 19.18 | 3.9 | 18% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 24.1 | 32 | 0 | 728 | 795 | 0 | 0 | 2.83 | 4.13 | 1.5 | 17% |
| 17 | overwrite | 23.3 | 5 | 0 | 795 | 0 | 0 | 0 | 17.59 | 18.13 | 1.0 | 14% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 20.6 | 16 | 33 | 0 | 728 | 0 | 0 | 2.98 | 15.82 | 5.3 | 14% |
| 6 | collect | 12.0 | 16 | 0 | 0 | 0 | 0 | 0 | 2.53 | 8.85 | 3.5 | 9% |
| 37 | $anonfun$withThreadLocalCaptured$2 | 8.9 | 28 | 0 | 0 | 68 | 0 | 0 | 1.10 | 2.33 | 2.1 | 6% |
| 88 | collect | 5.4 | 20 | 0 | 0 | 4 | 0 | 0 | 0.77 | 1.76 | 2.3 | 3% |
| 86 | collect | 5.2 | 20 | 0 | 0 | 0 | 0 | 0 | 0.83 | 1.83 | 2.2 | 3% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 3.7 | 4 | 0 | 25 | 32 | 0 | 0 | 3.65 | 3.66 | 1.0 | 3% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 3.4 | 28 | 2 | 0 | 6 | 0 | 0 | 0.17 | 2.17 | 12.5 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 4.2 | 16 | 0 | 0 | 19 | 0 | 0 | 0.66 | 2.71 | 4.1 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 4.2 | 5 | 0 | 68 | 0 | 0 | 0 | 2.48 | 2.94 | 1.2 | 2% |

Totals over all stages: input 70 MiB, shuffle read 1,665 MiB, shuffle write 1,665 MiB, spill memory 0 MiB, spill disk 0 MiB.

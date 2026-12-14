Application `local-1797256413050` (kk-rebuild-2025-12), wall 79.2 s, 87 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 9.2 | 8 | 0 | 245 | 262 | 0 | 0 | 4.82 | 5.40 | 1.1 | 17% |
| 2 | collect | 9.1 | 8 | 15 | 0 | 0 | 0 | 0 | 4.91 | 8.83 | 1.8 | 14% |
| 17 | overwrite | 7.5 | 5 | 0 | 262 | 0 | 0 | 0 | 5.83 | 6.62 | 1.1 | 12% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 7.9 | 8 | 15 | 0 | 245 | 0 | 0 | 3.39 | 7.77 | 2.3 | 12% |
| 88 | collect | 4.0 | 8 | 0 | 0 | 0 | 0 | 0 | 1.63 | 2.14 | 1.3 | 6% |
| 85 | collect | 4.5 | 8 | 0 | 0 | 1 | 0 | 0 | 1.82 | 2.16 | 1.2 | 6% |
| 6 | collect | 3.3 | 8 | 0 | 0 | 0 | 0 | 0 | 2.36 | 3.05 | 1.3 | 6% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 3.5 | 9 | 0 | 0 | 22 | 0 | 0 | 1.27 | 2.01 | 1.6 | 6% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 2.1 | 4 | 0 | 6 | 11 | 0 | 0 | 1.98 | 2.06 | 1.0 | 4% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 2.1 | 8 | 0 | 0 | 6 | 0 | 0 | 0.96 | 1.97 | 2.0 | 3% |
| 0 | append | 1.6 | 4 | 0 | 0 | 0 | 0 | 0 | 1.25 | 1.52 | 1.2 | 2% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 1.1 | 9 | 2 | 0 | 2 | 0 | 0 | 0.29 | 0.78 | 2.7 | 2% |

Totals over all stages: input 43 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

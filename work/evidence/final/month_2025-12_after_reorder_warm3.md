Application `local-1797237607385` (kk-rebuild-2025-12), wall 97.8 s, 67 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 70 | $anonfun$withThreadLocalCaptured$2 | 12.6 | 123 | 6 | 0 | 6 | 0 | 0 | 0.34 | 1.06 | 3.1 | 17% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 9.7 | 8 | 0 | 245 | 262 | 0 | 0 | 5.37 | 5.98 | 1.1 | 13% |
| 75 | $anonfun$withThreadLocalCaptured$2 | 9.3 | 123 | 6 | 0 | 0 | 0 | 0 | 0.26 | 1.26 | 4.8 | 12% |
| 2 | collect | 10.3 | 8 | 15 | 0 | 0 | 0 | 0 | 5.70 | 10.01 | 1.8 | 12% |
| 17 | overwrite | 7.9 | 5 | 0 | 262 | 0 | 0 | 0 | 6.00 | 6.56 | 1.1 | 9% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 8.3 | 8 | 15 | 0 | 245 | 0 | 0 | 3.00 | 8.08 | 2.7 | 9% |
| 6 | collect | 3.5 | 8 | 0 | 0 | 0 | 0 | 0 | 2.41 | 3.27 | 1.4 | 4% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.2 | 9 | 0 | 0 | 22 | 0 | 0 | 1.33 | 1.67 | 1.2 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 2.0 | 4 | 0 | 6 | 11 | 0 | 0 | 1.93 | 1.95 | 1.0 | 3% |
| 0 | append | 1.8 | 4 | 0 | 0 | 0 | 0 | 0 | 1.32 | 1.65 | 1.2 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 1.4 | 5 | 0 | 22 | 0 | 0 | 0 | 1.23 | 1.33 | 1.1 | 2% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 1.4 | 9 | 0 | 0 | 4 | 0 | 0 | 0.58 | 0.96 | 1.6 | 2% |

Totals over all stages: input 45 MiB, shuffle read 564 MiB, shuffle write 564 MiB, spill memory 0 MiB, spill disk 0 MiB.

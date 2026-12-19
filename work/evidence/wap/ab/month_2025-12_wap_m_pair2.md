Application `local-1797256674221` (kk-rebuild-2025-12), wall 73.7 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 9.6 | 8 | 0 | 245 | 262 | 0 | 0 | 5.01 | 5.97 | 1.2 | 20% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 9.6 | 8 | 15 | 0 | 245 | 0 | 0 | 4.67 | 9.37 | 2.0 | 17% |
| 7 | overwrite | 8.3 | 5 | 0 | 262 | 0 | 0 | 0 | 5.80 | 6.72 | 1.2 | 15% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 3.7 | 9 | 0 | 0 | 22 | 0 | 0 | 1.15 | 2.33 | 2.0 | 7% |
| 87 | collect | 4.0 | 8 | 0 | 0 | 1 | 0 | 0 | 1.35 | 2.36 | 1.7 | 6% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 2.6 | 4 | 0 | 6 | 11 | 0 | 0 | 2.46 | 2.54 | 1.0 | 5% |
| 89 | collect | 3.3 | 8 | 0 | 0 | 0 | 0 | 0 | 1.17 | 1.68 | 1.4 | 5% |
| 10 | collect | 2.0 | 9 | 0 | 0 | 0 | 0 | 0 | 0.63 | 1.54 | 2.5 | 4% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 2.6 | 8 | 0 | 0 | 6 | 0 | 0 | 1.22 | 2.33 | 1.9 | 4% |
| 0 | append | 1.9 | 4 | 0 | 0 | 0 | 0 | 0 | 1.46 | 1.77 | 1.2 | 3% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 1.1 | 9 | 2 | 0 | 2 | 0 | 0 | 0.45 | 0.70 | 1.6 | 2% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 1.3 | 5 | 0 | 22 | 0 | 0 | 0 | 0.93 | 1.13 | 1.2 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

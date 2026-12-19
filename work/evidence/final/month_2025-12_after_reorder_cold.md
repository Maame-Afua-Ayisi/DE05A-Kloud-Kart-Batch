Application `local-1797237143038` (kk-rebuild-2025-12), wall 211.7 s, 67 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 70 | $anonfun$withThreadLocalCaptured$2 | 108.4 | 123 | 6 | 0 | 6 | 0 | 0 | 3.30 | 6.64 | 2.0 | 58% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 12.0 | 123 | 6 | 0 | 0 | 0 | 0 | 0.34 | 1.44 | 4.2 | 6% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 10.1 | 8 | 0 | 245 | 262 | 0 | 0 | 5.73 | 6.12 | 1.1 | 5% |
| 2 | collect | 10.5 | 8 | 15 | 0 | 0 | 0 | 0 | 5.76 | 10.24 | 1.8 | 5% |
| 69 | $anonfun$withThreadLocalCaptured$2 | 8.7 | 9 | 0 | 0 | 0 | 0 | 0 | 3.52 | 5.20 | 1.5 | 4% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 9.0 | 8 | 15 | 0 | 245 | 0 | 0 | 4.04 | 8.84 | 2.2 | 4% |
| 17 | overwrite | 8.5 | 5 | 0 | 262 | 0 | 0 | 0 | 6.34 | 6.67 | 1.1 | 4% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 5.7 | 8 | 0 | 0 | 4 | 0 | 0 | 2.04 | 2.50 | 1.2 | 2% |
| 6 | collect | 3.6 | 8 | 0 | 0 | 0 | 0 | 0 | 3.05 | 3.38 | 1.1 | 2% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.2 | 9 | 0 | 0 | 22 | 0 | 0 | 1.28 | 1.67 | 1.3 | 2% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 2.1 | 4 | 0 | 6 | 11 | 0 | 0 | 2.08 | 2.09 | 1.0 | 1% |
| 0 | append | 2.0 | 4 | 0 | 0 | 0 | 0 | 0 | 1.58 | 1.90 | 1.2 | 1% |

Totals over all stages: input 45 MiB, shuffle read 564 MiB, shuffle write 564 MiB, spill memory 0 MiB, spill disk 0 MiB.

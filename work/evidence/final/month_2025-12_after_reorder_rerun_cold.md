Application `local-1797238367627` (kk-rebuild-2025-12), wall 113.9 s, 67 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 70 | $anonfun$withThreadLocalCaptured$2 | 15.2 | 123 | 6 | 0 | 6 | 0 | 0 | 0.45 | 1.31 | 2.9 | 17% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 10.5 | 123 | 6 | 0 | 0 | 0 | 0 | 0.28 | 1.77 | 6.4 | 12% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 10.6 | 8 | 0 | 245 | 262 | 0 | 0 | 5.15 | 6.23 | 1.2 | 12% |
| 2 | collect | 11.0 | 8 | 15 | 0 | 0 | 0 | 0 | 6.44 | 10.69 | 1.7 | 11% |
| 17 | overwrite | 10.4 | 5 | 0 | 262 | 0 | 0 | 0 | 8.03 | 8.57 | 1.1 | 11% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 9.1 | 8 | 15 | 0 | 245 | 0 | 0 | 3.90 | 8.94 | 2.3 | 9% |
| 6 | collect | 4.1 | 8 | 0 | 0 | 0 | 0 | 0 | 3.13 | 4.00 | 1.3 | 5% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.7 | 9 | 0 | 0 | 22 | 0 | 0 | 1.46 | 2.00 | 1.4 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 1.8 | 4 | 0 | 6 | 11 | 0 | 0 | 1.68 | 1.77 | 1.1 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 2.6 | 8 | 0 | 0 | 6 | 0 | 0 | 0.92 | 2.33 | 2.5 | 2% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 1.7 | 9 | 0 | 0 | 4 | 0 | 0 | 0.68 | 0.99 | 1.4 | 2% |
| 0 | append | 1.8 | 4 | 0 | 0 | 0 | 0 | 0 | 1.38 | 1.65 | 1.2 | 2% |

Totals over all stages: input 45 MiB, shuffle read 564 MiB, shuffle write 564 MiB, spill memory 0 MiB, spill disk 0 MiB.

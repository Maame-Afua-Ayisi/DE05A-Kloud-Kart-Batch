Application `local-1797322623001` (kk-rebuild-full), wall 1,663.9 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 428.8 | 64 | 0 | 11,444 | 12,497 | 68,352 | 8,760 | 25.45 | 34.53 | 1.4 | 29% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 344.0 | 621 | 45 | 0 | 11,444 | 0 | 0 | 0.32 | 26.99 | 85.7 | 23% |
| 7 | overwrite | 344.5 | 69 | 0 | 12,497 | 0 | 0 | 0 | 20.24 | 32.70 | 1.6 | 23% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 133.1 | 69 | 7 | 0 | 1,144 | 0 | 0 | 8.02 | 9.68 | 1.2 | 9% |
| 10 | collect | 34.6 | 69 | 7 | 0 | 1 | 0 | 0 | 1.86 | 4.01 | 2.2 | 2% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 31.1 | 69 | 7 | 0 | 24 | 0 | 0 | 1.73 | 2.96 | 1.7 | 2% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 30.6 | 64 | 0 | 1,144 | 4 | 0 | 0 | 1.73 | 2.52 | 1.5 | 2% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 27.5 | 16 | 0 | 409 | 512 | 4,352 | 89 | 5.64 | 10.46 | 1.9 | 2% |
| 23 | overwrite | 27.4 | 5 | 0 | 512 | 0 | 0 | 0 | 23.06 | 23.85 | 1.0 | 2% |
| 89 | $anonfun$withThreadLocalCaptured$2 | 25.4 | 69 | 7 | 0 | 0 | 0 | 0 | 1.42 | 2.02 | 1.4 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 17.0 | 19 | 0 | 0 | 315 | 0 | 0 | 3.17 | 8.01 | 2.5 | 1% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 12.7 | 69 | 62 | 0 | 94 | 0 | 0 | 0.62 | 2.10 | 3.4 | 1% |

Totals over all stages: input 136 MiB, shuffle read 26,246 MiB, shuffle write 26,246 MiB, spill memory 72,704 MiB, spill disk 8,849 MiB.

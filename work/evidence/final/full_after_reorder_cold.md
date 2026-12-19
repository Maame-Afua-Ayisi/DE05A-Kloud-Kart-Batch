Application `local-1797234440530` (kk-rebuild-full), wall 628.9 s, 68 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | collect | 138.4 | 303 | 23 | 0 | 0 | 0 | 0 | 0.24 | 27.29 | 113.3 | 24% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 125.8 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.47 | 11.31 | 1.5 | 21% |
| 17 | overwrite | 109.5 | 20 | 0 | 4,158 | 0 | 0 | 0 | 20.54 | 28.86 | 1.4 | 18% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 102.2 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.20 | 20.75 | 101.2 | 17% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 32.7 | 123 | 6 | 0 | 343 | 0 | 0 | 1.01 | 2.06 | 2.0 | 5% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 12.5 | 123 | 6 | 0 | 0 | 0 | 0 | 0.38 | 0.93 | 2.5 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 12.6 | 5 | 0 | 133 | 169 | 1,344 | 51 | 9.61 | 9.98 | 1.0 | 2% |
| 77 | $anonfun$withThreadLocalCaptured$2 | 10.3 | 123 | 6 | 0 | 6 | 0 | 0 | 0.30 | 1.13 | 3.8 | 2% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 10.7 | 13 | 0 | 343 | 1 | 0 | 0 | 2.73 | 3.44 | 1.3 | 2% |
| 29 | overwrite | 8.1 | 5 | 0 | 169 | 0 | 0 | 0 | 6.36 | 6.76 | 1.1 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 7.0 | 9 | 0 | 0 | 106 | 0 | 0 | 2.75 | 4.89 | 1.8 | 1% |
| 6 | collect | 6.8 | 9 | 0 | 0 | 0 | 0 | 0 | 2.06 | 4.85 | 2.4 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

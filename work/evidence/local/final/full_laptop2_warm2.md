Application `local-1797496051115` (kk-rebuild-full), wall 910.1 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 206.0 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 12.51 | 17.78 | 1.4 | 25% |
| 7 | overwrite | 205.3 | 20 | 0 | 4,158 | 0 | 0 | 0 | 40.56 | 51.32 | 1.3 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 182.1 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.38 | 34.34 | 89.7 | 22% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 68.3 | 123 | 6 | 0 | 343 | 0 | 0 | 2.12 | 4.40 | 2.1 | 8% |
| 10 | collect | 43.2 | 123 | 6 | 0 | 1 | 0 | 0 | 1.03 | 6.88 | 6.7 | 5% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 31.6 | 5 | 0 | 133 | 169 | 1,344 | 51 | 26.11 | 26.58 | 1.0 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 23.4 | 13 | 0 | 343 | 1 | 0 | 0 | 5.89 | 6.84 | 1.2 | 2% |
| 23 | overwrite | 19.2 | 5 | 0 | 169 | 0 | 0 | 0 | 16.07 | 16.79 | 1.0 | 2% |
| 87 | $anonfun$withThreadLocalCaptured$2 | 16.7 | 123 | 6 | 0 | 6 | 0 | 0 | 0.44 | 1.62 | 3.7 | 2% |
| 90 | $anonfun$withThreadLocalCaptured$2 | 13.5 | 123 | 6 | 0 | 0 | 0 | 0 | 0.37 | 1.70 | 4.6 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 12.8 | 9 | 0 | 0 | 106 | 0 | 0 | 4.46 | 9.11 | 2.0 | 1% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 9.4 | 122 | 54 | 0 | 27 | 0 | 0 | 0.23 | 1.35 | 6.0 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

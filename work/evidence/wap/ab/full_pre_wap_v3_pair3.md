Application `local-1797254879987` (kk-rebuild-full), wall 639.1 s, 79 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 140.0 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 8.49 | 11.76 | 1.4 | 23% |
| 17 | overwrite | 133.3 | 20 | 0 | 4,158 | 0 | 0 | 0 | 26.16 | 30.97 | 1.2 | 22% |
| 2 | collect | 114.6 | 303 | 23 | 0 | 0 | 0 | 0 | 0.25 | 25.38 | 100.3 | 19% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 97.2 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.21 | 17.96 | 85.1 | 16% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 32.8 | 123 | 6 | 0 | 343 | 0 | 0 | 1.02 | 2.07 | 2.0 | 5% |
| 89 | $anonfun$withThreadLocalCaptured$2 | 12.0 | 123 | 6 | 0 | 0 | 0 | 0 | 0.36 | 1.00 | 2.8 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 13.7 | 5 | 0 | 133 | 169 | 1,344 | 51 | 10.62 | 11.04 | 1.0 | 2% |
| 86 | $anonfun$withThreadLocalCaptured$2 | 11.5 | 123 | 6 | 0 | 6 | 0 | 0 | 0.33 | 1.10 | 3.3 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 11.1 | 13 | 0 | 343 | 1 | 0 | 0 | 2.82 | 3.58 | 1.3 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 8.4 | 9 | 0 | 0 | 106 | 0 | 0 | 3.27 | 5.16 | 1.6 | 1% |
| 29 | overwrite | 8.2 | 5 | 0 | 169 | 0 | 0 | 0 | 6.99 | 7.35 | 1.1 | 1% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 7.4 | 122 | 54 | 0 | 27 | 0 | 0 | 0.14 | 2.94 | 21.2 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

Application `local-1797190347600` (kk-rebuild-full), wall 571.7 s, 68 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | $anonfun$withThreadLocalCaptured$2 | 121.5 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.39 | 10.48 | 1.4 | 23% |
| 13 | overwrite | 109.1 | 20 | 0 | 4,158 | 0 | 0 | 0 | 21.76 | 24.70 | 1.1 | 20% |
| 4 | collect | 106.1 | 303 | 23 | 0 | 0 | 0 | 0 | 0.23 | 24.10 | 105.3 | 20% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 88.5 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.22 | 15.60 | 71.2 | 17% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 31.7 | 123 | 6 | 0 | 343 | 0 | 0 | 0.98 | 2.25 | 2.3 | 6% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 12.5 | 123 | 6 | 0 | 6 | 0 | 0 | 0.36 | 1.10 | 3.1 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 13.6 | 5 | 0 | 133 | 169 | 1,344 | 51 | 10.26 | 10.48 | 1.0 | 2% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 11.2 | 13 | 0 | 343 | 1 | 0 | 0 | 2.91 | 3.56 | 1.2 | 2% |
| 76 | $anonfun$withThreadLocalCaptured$2 | 8.5 | 123 | 6 | 0 | 0 | 0 | 0 | 0.24 | 1.09 | 4.6 | 2% |
| 16 | collect | 7.7 | 9 | 0 | 0 | 0 | 0 | 0 | 3.46 | 4.26 | 1.2 | 1% |
| 29 | overwrite | 7.4 | 5 | 0 | 169 | 0 | 0 | 0 | 5.89 | 6.17 | 1.0 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 6.4 | 9 | 0 | 0 | 106 | 0 | 0 | 2.26 | 4.39 | 1.9 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

Application `local-1797248897693` (kk-rebuild-full), wall 531.3 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 135.9 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 8.15 | 13.11 | 1.6 | 28% |
| 7 | overwrite | 118.7 | 20 | 0 | 4,158 | 0 | 0 | 0 | 23.01 | 28.34 | 1.2 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 99.6 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.23 | 18.54 | 81.3 | 20% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 38.3 | 123 | 6 | 0 | 343 | 0 | 0 | 1.18 | 2.50 | 2.1 | 8% |
| 10 | collect | 16.2 | 123 | 6 | 0 | 1 | 0 | 0 | 0.44 | 2.78 | 6.3 | 3% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 16.9 | 5 | 0 | 133 | 169 | 1,344 | 51 | 13.24 | 13.53 | 1.0 | 3% |
| 89 | $anonfun$withThreadLocalCaptured$2 | 13.4 | 123 | 6 | 0 | 6 | 0 | 0 | 0.39 | 1.12 | 2.9 | 3% |
| 87 | $anonfun$withThreadLocalCaptured$2 | 11.9 | 123 | 6 | 0 | 0 | 0 | 0 | 0.35 | 0.88 | 2.5 | 2% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 12.8 | 13 | 0 | 343 | 1 | 0 | 0 | 3.40 | 3.65 | 1.1 | 2% |
| 23 | overwrite | 10.2 | 5 | 0 | 169 | 0 | 0 | 0 | 8.05 | 8.52 | 1.1 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 7.7 | 9 | 0 | 0 | 106 | 0 | 0 | 2.73 | 5.30 | 1.9 | 1% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 4.5 | 122 | 54 | 0 | 27 | 0 | 0 | 0.12 | 0.62 | 5.2 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

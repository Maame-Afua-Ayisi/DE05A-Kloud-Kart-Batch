Application `local-1797235613317` (kk-rebuild-full), wall 515.0 s, 68 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 106.2 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 6.45 | 10.21 | 1.6 | 22% |
| 17 | overwrite | 99.1 | 20 | 0 | 4,158 | 0 | 0 | 0 | 19.23 | 23.11 | 1.2 | 20% |
| 2 | collect | 87.1 | 303 | 23 | 0 | 0 | 0 | 0 | 0.21 | 19.24 | 90.7 | 18% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 81.9 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.17 | 15.41 | 88.5 | 17% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 29.4 | 123 | 6 | 0 | 343 | 0 | 0 | 0.90 | 1.94 | 2.1 | 6% |
| 75 | $anonfun$withThreadLocalCaptured$2 | 11.8 | 123 | 6 | 0 | 0 | 0 | 0 | 0.36 | 0.94 | 2.6 | 2% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 11.9 | 123 | 6 | 0 | 6 | 0 | 0 | 0.36 | 1.00 | 2.8 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 12.5 | 5 | 0 | 133 | 169 | 1,344 | 51 | 9.92 | 10.03 | 1.0 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 11.1 | 13 | 0 | 343 | 1 | 0 | 0 | 2.70 | 3.25 | 1.2 | 2% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 8.7 | 122 | 54 | 0 | 27 | 0 | 0 | 0.18 | 2.07 | 11.8 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 6.7 | 9 | 0 | 0 | 106 | 0 | 0 | 2.67 | 4.18 | 1.6 | 1% |
| 29 | overwrite | 7.2 | 5 | 0 | 169 | 0 | 0 | 0 | 5.39 | 5.86 | 1.1 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

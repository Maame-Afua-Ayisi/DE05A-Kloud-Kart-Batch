Application `local-1797187806010` (kk-rebuild-full), wall 591.3 s, 65 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | $anonfun$withThreadLocalCaptured$2 | 122.7 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.34 | 12.53 | 1.7 | 22% |
| 13 | overwrite | 110.4 | 20 | 0 | 4,158 | 0 | 0 | 0 | 22.02 | 25.89 | 1.2 | 19% |
| 4 | collect | 104.0 | 303 | 23 | 0 | 0 | 0 | 0 | 0.23 | 21.28 | 94.2 | 19% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 84.1 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.20 | 15.92 | 80.4 | 15% |
| 37 | $anonfun$withThreadLocalCaptured$2 | 31.0 | 123 | 6 | 0 | 343 | 0 | 0 | 0.95 | 2.06 | 2.2 | 6% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 37.6 | 6 | 0 | 343 | 0 | 5,670 | 207 | 20.37 | 20.59 | 1.0 | 5% |
| 24 | $anonfun$withThreadLocalCaptured$2 | 11.6 | 5 | 0 | 133 | 168 | 1,440 | 68 | 10.90 | 11.31 | 1.0 | 2% |
| 69 | $anonfun$withThreadLocalCaptured$2 | 11.5 | 123 | 6 | 0 | 6 | 0 | 0 | 0.33 | 1.03 | 3.1 | 2% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 10.2 | 123 | 6 | 0 | 0 | 0 | 0 | 0.29 | 1.33 | 4.6 | 2% |
| 16 | collect | 7.8 | 9 | 0 | 0 | 0 | 0 | 0 | 3.58 | 4.24 | 1.2 | 1% |
| 28 | overwrite | 7.8 | 5 | 0 | 168 | 0 | 0 | 0 | 6.21 | 6.60 | 1.1 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 6.7 | 9 | 0 | 0 | 106 | 0 | 0 | 2.01 | 4.80 | 2.4 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,704 MiB, shuffle write 8,704 MiB, spill memory 7,110 MiB, spill disk 276 MiB.

Application `local-1797184755182` (kk-rebuild-full), wall 631.2 s, 66 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | collect | 133.6 | 303 | 23 | 0 | 4 | 0 | 0 | 0.26 | 28.90 | 110.3 | 24% |
| 11 | $anonfun$withThreadLocalCaptured$2 | 113.6 | 64 | 0 | 7,372 | 8,385 | 0 | 0 | 6.86 | 10.81 | 1.6 | 20% |
| 9 | $anonfun$withThreadLocalCaptured$2 | 99.7 | 303 | 23 | 0 | 7,372 | 0 | 0 | 0.21 | 18.07 | 86.1 | 18% |
| 14 | overwrite | 100.9 | 30 | 0 | 8,385 | 0 | 0 | 0 | 13.54 | 17.68 | 1.3 | 17% |
| 39 | $anonfun$withThreadLocalCaptured$2 | 29.3 | 123 | 6 | 0 | 685 | 0 | 0 | 0.89 | 1.74 | 2.0 | 5% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 23.7 | 6 | 0 | 685 | 1 | 3,908 | 329 | 17.72 | 18.22 | 1.0 | 4% |
| 17 | collect | 11.7 | 9 | 0 | 0 | 0 | 0 | 0 | 5.04 | 6.84 | 1.4 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 11.6 | 5 | 0 | 229 | 338 | 1,312 | 102 | 10.75 | 11.23 | 1.0 | 2% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 8.9 | 123 | 6 | 0 | 15 | 0 | 0 | 0.26 | 0.70 | 2.7 | 2% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 8.6 | 123 | 6 | 0 | 0 | 0 | 0 | 0.25 | 0.87 | 3.5 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 7.6 | 9 | 0 | 0 | 191 | 0 | 0 | 2.33 | 5.94 | 2.6 | 1% |
| 29 | overwrite | 7.9 | 5 | 0 | 338 | 0 | 0 | 0 | 6.08 | 6.52 | 1.1 | 1% |

Totals over all stages: input 119 MiB, shuffle read 17,166 MiB, shuffle write 17,166 MiB, spill memory 5,220 MiB, spill disk 431 MiB.

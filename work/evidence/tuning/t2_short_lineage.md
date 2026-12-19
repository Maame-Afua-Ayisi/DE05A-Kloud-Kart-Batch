Application `local-1797184057843` (kk-rebuild-full), wall 658.2 s, 66 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | collect | 140.5 | 303 | 23 | 0 | 4 | 0 | 0 | 0.28 | 30.53 | 107.5 | 24% |
| 11 | $anonfun$withThreadLocalCaptured$2 | 118.7 | 64 | 0 | 7,372 | 8,385 | 0 | 0 | 7.21 | 10.64 | 1.5 | 20% |
| 9 | $anonfun$withThreadLocalCaptured$2 | 102.9 | 303 | 23 | 0 | 7,372 | 0 | 0 | 0.22 | 19.48 | 89.7 | 17% |
| 14 | overwrite | 100.3 | 30 | 0 | 8,385 | 0 | 0 | 0 | 13.43 | 18.24 | 1.4 | 17% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 30.0 | 123 | 6 | 0 | 685 | 0 | 0 | 0.94 | 1.92 | 2.0 | 5% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 35.0 | 6 | 0 | 685 | 1 | 5,669 | 479 | 18.20 | 19.07 | 1.0 | 4% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 11.4 | 5 | 0 | 229 | 338 | 1,312 | 102 | 10.78 | 11.20 | 1.0 | 2% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 10.7 | 123 | 6 | 0 | 15 | 0 | 0 | 0.32 | 1.04 | 3.2 | 2% |
| 17 | collect | 10.7 | 9 | 0 | 0 | 0 | 0 | 0 | 4.77 | 6.30 | 1.3 | 2% |
| 73 | $anonfun$withThreadLocalCaptured$2 | 9.3 | 123 | 6 | 0 | 0 | 0 | 0 | 0.26 | 0.75 | 2.8 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 8.0 | 9 | 0 | 0 | 191 | 0 | 0 | 2.69 | 5.68 | 2.1 | 1% |
| 29 | overwrite | 7.3 | 5 | 0 | 338 | 0 | 0 | 0 | 5.53 | 6.04 | 1.1 | 1% |

Totals over all stages: input 119 MiB, shuffle read 17,166 MiB, shuffle write 17,166 MiB, spill memory 6,981 MiB, spill disk 581 MiB.

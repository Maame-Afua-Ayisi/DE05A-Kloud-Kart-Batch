Application `local-1797188417969` (kk-rebuild-full), wall 590.3 s, 65 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | $anonfun$withThreadLocalCaptured$2 | 123.8 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.42 | 11.89 | 1.6 | 23% |
| 13 | overwrite | 115.6 | 20 | 0 | 4,158 | 0 | 0 | 0 | 22.71 | 26.68 | 1.2 | 21% |
| 4 | collect | 108.3 | 303 | 23 | 0 | 0 | 0 | 0 | 0.23 | 25.86 | 111.5 | 20% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 84.7 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.20 | 15.21 | 78.0 | 16% |
| 37 | $anonfun$withThreadLocalCaptured$2 | 33.5 | 123 | 6 | 0 | 343 | 0 | 0 | 1.02 | 2.13 | 2.1 | 6% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 15.1 | 13 | 0 | 343 | 1 | 0 | 0 | 3.29 | 5.17 | 1.6 | 2% |
| 24 | $anonfun$withThreadLocalCaptured$2 | 13.2 | 5 | 0 | 133 | 169 | 1,344 | 51 | 10.10 | 10.38 | 1.0 | 2% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 9.8 | 123 | 6 | 0 | 6 | 0 | 0 | 0.29 | 1.00 | 3.5 | 2% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 9.5 | 123 | 6 | 0 | 0 | 0 | 0 | 0.28 | 0.81 | 2.9 | 2% |
| 16 | collect | 8.4 | 9 | 0 | 0 | 0 | 0 | 0 | 3.49 | 4.85 | 1.4 | 1% |
| 28 | overwrite | 8.0 | 5 | 0 | 169 | 0 | 0 | 0 | 6.35 | 6.56 | 1.0 | 1% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 6.5 | 9 | 0 | 0 | 106 | 0 | 0 | 2.00 | 5.12 | 2.6 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

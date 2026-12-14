Application `local-1797253754793` (kk-rebuild-full), wall 606.4 s, 79 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 123.7 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.39 | 12.47 | 1.7 | 22% |
| 17 | overwrite | 124.1 | 20 | 0 | 4,158 | 0 | 0 | 0 | 23.95 | 29.11 | 1.2 | 21% |
| 2 | collect | 99.6 | 303 | 23 | 0 | 0 | 0 | 0 | 0.23 | 21.99 | 96.9 | 18% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 96.3 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.21 | 17.10 | 81.1 | 17% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 37.9 | 123 | 6 | 0 | 343 | 0 | 0 | 1.16 | 2.51 | 2.2 | 7% |
| 86 | $anonfun$withThreadLocalCaptured$2 | 14.2 | 123 | 6 | 0 | 6 | 0 | 0 | 0.42 | 1.09 | 2.6 | 2% |
| 25 | $anonfun$withThreadLocalCaptured$2 | 14.7 | 5 | 0 | 133 | 169 | 1,344 | 51 | 11.04 | 11.30 | 1.0 | 2% |
| 88 | $anonfun$withThreadLocalCaptured$2 | 11.2 | 123 | 6 | 0 | 0 | 0 | 0 | 0.33 | 1.21 | 3.6 | 2% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 12.9 | 13 | 0 | 343 | 1 | 0 | 0 | 3.27 | 3.91 | 1.2 | 2% |
| 21 | $anonfun$withThreadLocalCaptured$2 | 7.5 | 122 | 54 | 0 | 27 | 0 | 0 | 0.14 | 2.34 | 16.5 | 1% |
| 29 | overwrite | 8.2 | 5 | 0 | 169 | 0 | 0 | 0 | 6.44 | 6.89 | 1.1 | 1% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 7.3 | 9 | 0 | 0 | 106 | 0 | 0 | 2.94 | 4.67 | 1.6 | 1% |

Totals over all stages: input 119 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

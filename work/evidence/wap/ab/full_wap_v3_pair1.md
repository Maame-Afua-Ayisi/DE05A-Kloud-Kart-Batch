Application `local-1797253202102` (kk-rebuild-full), wall 536.9 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | overwrite | 139.5 | 20 | 0 | 4,158 | 0 | 0 | 0 | 27.71 | 32.95 | 1.2 | 28% |
| 4 | $anonfun$withThreadLocalCaptured$2 | 124.4 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 7.47 | 10.84 | 1.4 | 25% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 97.8 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.23 | 19.87 | 88.3 | 20% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 36.1 | 123 | 6 | 0 | 343 | 0 | 0 | 1.13 | 2.49 | 2.2 | 7% |
| 10 | collect | 20.1 | 123 | 6 | 0 | 1 | 0 | 0 | 0.57 | 2.62 | 4.6 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 14.8 | 5 | 0 | 133 | 169 | 1,344 | 51 | 11.46 | 11.74 | 1.0 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 13.5 | 13 | 0 | 343 | 1 | 0 | 0 | 3.41 | 3.88 | 1.1 | 2% |
| 92 | $anonfun$withThreadLocalCaptured$2 | 11.2 | 123 | 6 | 0 | 6 | 0 | 0 | 0.33 | 0.87 | 2.6 | 2% |
| 89 | $anonfun$withThreadLocalCaptured$2 | 10.3 | 123 | 6 | 0 | 0 | 0 | 0 | 0.29 | 1.23 | 4.2 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 8.2 | 9 | 0 | 0 | 106 | 0 | 0 | 2.71 | 5.62 | 2.1 | 2% |
| 23 | overwrite | 8.3 | 5 | 0 | 169 | 0 | 0 | 0 | 6.18 | 6.55 | 1.1 | 1% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 5.7 | 122 | 54 | 0 | 27 | 0 | 0 | 0.15 | 0.75 | 4.9 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

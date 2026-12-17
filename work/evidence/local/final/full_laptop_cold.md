Application `local-1797436542389` (kk-rebuild-full), wall 940.9 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | overwrite | 244.7 | 20 | 0 | 4,158 | 0 | 0 | 0 | 47.90 | 58.27 | 1.2 | 27% |
| 4 | $anonfun$withThreadLocalCaptured$2 | 239.1 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 14.71 | 19.40 | 1.3 | 27% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 172.5 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.43 | 32.23 | 74.4 | 20% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 58.8 | 123 | 6 | 0 | 343 | 0 | 0 | 1.79 | 3.91 | 2.2 | 7% |
| 10 | collect | 33.9 | 123 | 6 | 0 | 1 | 0 | 0 | 0.94 | 5.64 | 6.0 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 30.1 | 5 | 0 | 133 | 169 | 1,344 | 51 | 25.14 | 25.25 | 1.0 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 21.8 | 13 | 0 | 343 | 1 | 0 | 0 | 5.51 | 6.93 | 1.3 | 2% |
| 87 | $anonfun$withThreadLocalCaptured$2 | 17.0 | 123 | 6 | 0 | 0 | 0 | 0 | 0.49 | 1.52 | 3.1 | 2% |
| 91 | $anonfun$withThreadLocalCaptured$2 | 16.9 | 123 | 6 | 0 | 6 | 0 | 0 | 0.46 | 1.97 | 4.3 | 2% |
| 23 | overwrite | 15.3 | 5 | 0 | 169 | 0 | 0 | 0 | 13.35 | 13.71 | 1.0 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 11.4 | 9 | 0 | 0 | 106 | 0 | 0 | 4.30 | 8.06 | 1.9 | 1% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 7.8 | 122 | 54 | 0 | 27 | 0 | 0 | 0.20 | 0.99 | 4.9 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

Application `local-1797497005981` (kk-rebuild-full), wall 834.1 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 211.4 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 12.77 | 16.41 | 1.3 | 27% |
| 7 | overwrite | 204.1 | 20 | 0 | 4,158 | 0 | 0 | 0 | 41.19 | 51.24 | 1.2 | 26% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 149.1 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.36 | 27.36 | 75.2 | 19% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 57.3 | 123 | 6 | 0 | 343 | 0 | 0 | 1.75 | 3.73 | 2.1 | 7% |
| 10 | collect | 28.2 | 123 | 6 | 0 | 1 | 0 | 0 | 0.84 | 2.73 | 3.3 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 29.4 | 5 | 0 | 133 | 169 | 1,344 | 51 | 24.10 | 24.31 | 1.0 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 21.6 | 13 | 0 | 343 | 1 | 0 | 0 | 5.44 | 6.40 | 1.2 | 2% |
| 87 | $anonfun$withThreadLocalCaptured$2 | 16.9 | 123 | 6 | 0 | 6 | 0 | 0 | 0.47 | 1.59 | 3.4 | 2% |
| 23 | overwrite | 14.3 | 5 | 0 | 169 | 0 | 0 | 0 | 12.23 | 12.64 | 1.0 | 2% |
| 90 | $anonfun$withThreadLocalCaptured$2 | 13.4 | 123 | 6 | 0 | 0 | 0 | 0 | 0.37 | 1.78 | 4.8 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 13.3 | 9 | 0 | 0 | 106 | 0 | 0 | 4.85 | 9.75 | 2.0 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 8.6 | 122 | 54 | 0 | 27 | 0 | 0 | 0.23 | 1.06 | 4.7 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

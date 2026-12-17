Application `local-1797493789749` (kk-rebuild-full), wall 1,016.2 s, 81 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | $anonfun$withThreadLocalCaptured$2 | 251.4 | 303 | 23 | 0 | 3,823 | 0 | 0 | 0.37 | 58.35 | 159.4 | 26% |
| 4 | $anonfun$withThreadLocalCaptured$2 | 211.3 | 64 | 0 | 3,823 | 4,158 | 0 | 0 | 12.57 | 18.49 | 1.5 | 22% |
| 7 | overwrite | 201.3 | 20 | 0 | 4,158 | 0 | 0 | 0 | 39.73 | 47.71 | 1.2 | 21% |
| 42 | $anonfun$withThreadLocalCaptured$2 | 65.3 | 123 | 6 | 0 | 343 | 0 | 0 | 2.05 | 3.94 | 1.9 | 7% |
| 10 | collect | 52.8 | 123 | 6 | 0 | 1 | 0 | 0 | 1.59 | 3.83 | 2.4 | 5% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 40.5 | 5 | 0 | 133 | 169 | 1,344 | 51 | 29.50 | 30.09 | 1.0 | 3% |
| 23 | overwrite | 25.0 | 5 | 0 | 169 | 0 | 0 | 0 | 21.05 | 22.91 | 1.1 | 2% |
| 87 | $anonfun$withThreadLocalCaptured$2 | 22.7 | 123 | 6 | 0 | 6 | 0 | 0 | 0.60 | 3.47 | 5.8 | 2% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 25.6 | 13 | 0 | 343 | 1 | 0 | 0 | 6.22 | 7.20 | 1.2 | 2% |
| 91 | $anonfun$withThreadLocalCaptured$2 | 18.0 | 123 | 6 | 0 | 0 | 0 | 0 | 0.49 | 1.91 | 3.9 | 2% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 17.2 | 9 | 0 | 0 | 106 | 0 | 0 | 6.53 | 12.02 | 1.8 | 2% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 11.9 | 122 | 54 | 0 | 27 | 0 | 0 | 0.33 | 1.41 | 4.2 | 1% |

Totals over all stages: input 102 MiB, shuffle read 8,705 MiB, shuffle write 8,705 MiB, spill memory 1,344 MiB, spill disk 51 MiB.

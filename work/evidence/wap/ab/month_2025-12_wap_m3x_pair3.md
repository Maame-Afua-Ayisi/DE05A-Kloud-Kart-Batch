Application `local-1797257758467` (kk-rebuild-2025-12), wall 132.7 s, 88 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 24.3 | 32 | 0 | 728 | 795 | 0 | 0 | 2.74 | 5.23 | 1.9 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 23.0 | 16 | 33 | 0 | 728 | 0 | 0 | 4.59 | 15.44 | 3.4 | 20% |
| 7 | overwrite | 21.5 | 5 | 0 | 795 | 0 | 0 | 0 | 16.87 | 17.17 | 1.0 | 18% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 8.1 | 28 | 0 | 0 | 68 | 0 | 0 | 0.96 | 2.26 | 2.4 | 7% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 4.4 | 4 | 0 | 25 | 32 | 0 | 0 | 4.23 | 4.34 | 1.0 | 4% |
| 87 | collect | 4.5 | 20 | 0 | 0 | 4 | 0 | 0 | 0.80 | 1.87 | 2.3 | 4% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 5.0 | 16 | 0 | 0 | 19 | 0 | 0 | 0.88 | 3.47 | 4.0 | 4% |
| 91 | collect | 4.3 | 20 | 0 | 0 | 0 | 0 | 0 | 0.71 | 1.73 | 2.4 | 4% |
| 10 | collect | 3.5 | 28 | 0 | 0 | 0 | 0 | 0 | 0.34 | 1.37 | 4.0 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 3.4 | 5 | 0 | 68 | 0 | 0 | 0 | 2.24 | 2.30 | 1.0 | 2% |
| 0 | append | 1.8 | 4 | 0 | 0 | 0 | 0 | 0 | 1.29 | 1.67 | 1.3 | 1% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 1.5 | 28 | 2 | 0 | 6 | 0 | 0 | 0.16 | 0.47 | 3.0 | 1% |

Totals over all stages: input 37 MiB, shuffle read 1,666 MiB, shuffle write 1,666 MiB, spill memory 0 MiB, spill disk 0 MiB.

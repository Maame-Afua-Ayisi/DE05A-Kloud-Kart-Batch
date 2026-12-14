Application `local-1797240381924` (kk-rebuild-2025-12), wall 79.1 s, 87 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 9.1 | 8 | 0 | 245 | 262 | 0 | 0 | 4.73 | 5.26 | 1.1 | 17% |
| 2 | collect | 9.8 | 8 | 15 | 0 | 0 | 0 | 0 | 5.83 | 9.58 | 1.6 | 16% |
| 17 | overwrite | 8.5 | 5 | 0 | 262 | 0 | 0 | 0 | 6.42 | 6.69 | 1.0 | 13% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 8.2 | 8 | 15 | 0 | 245 | 0 | 0 | 3.59 | 7.99 | 2.2 | 12% |
| 88 | collect | 3.6 | 8 | 0 | 0 | 0 | 0 | 0 | 1.85 | 2.78 | 1.5 | 6% |
| 6 | collect | 3.2 | 8 | 0 | 0 | 0 | 0 | 0 | 2.56 | 3.04 | 1.2 | 6% |
| 85 | collect | 3.8 | 8 | 0 | 0 | 1 | 0 | 0 | 1.44 | 2.03 | 1.4 | 5% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.1 | 9 | 0 | 0 | 22 | 0 | 0 | 1.25 | 1.61 | 1.3 | 5% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 1.7 | 4 | 0 | 6 | 11 | 0 | 0 | 1.69 | 1.70 | 1.0 | 3% |
| 0 | append | 1.6 | 4 | 0 | 0 | 0 | 0 | 0 | 1.24 | 1.53 | 1.2 | 2% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 1.3 | 5 | 0 | 22 | 0 | 0 | 0 | 1.14 | 1.16 | 1.0 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 1.6 | 8 | 0 | 0 | 6 | 0 | 0 | 0.74 | 1.52 | 2.0 | 2% |

Totals over all stages: input 43 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

Application `local-1797256757136` (kk-rebuild-2025-12), wall 75.6 s, 87 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | $anonfun$withThreadLocalCaptured$2 | 8.7 | 8 | 0 | 245 | 262 | 0 | 0 | 4.92 | 5.22 | 1.1 | 17% |
| 2 | collect | 9.3 | 8 | 15 | 0 | 0 | 0 | 0 | 5.02 | 8.97 | 1.8 | 16% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 7.8 | 8 | 15 | 0 | 245 | 0 | 0 | 3.03 | 7.71 | 2.5 | 13% |
| 17 | overwrite | 7.7 | 5 | 0 | 262 | 0 | 0 | 0 | 5.58 | 5.92 | 1.1 | 13% |
| 6 | collect | 3.4 | 8 | 0 | 0 | 0 | 0 | 0 | 2.51 | 3.22 | 1.3 | 6% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.0 | 9 | 0 | 0 | 22 | 0 | 0 | 1.26 | 1.74 | 1.4 | 5% |
| 88 | collect | 2.9 | 8 | 0 | 0 | 1 | 0 | 0 | 1.07 | 1.44 | 1.3 | 4% |
| 86 | collect | 2.7 | 8 | 0 | 0 | 0 | 0 | 0 | 1.25 | 1.30 | 1.0 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 1.8 | 4 | 0 | 6 | 11 | 0 | 0 | 1.68 | 1.78 | 1.1 | 3% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 2.0 | 8 | 0 | 0 | 6 | 0 | 0 | 0.96 | 1.85 | 1.9 | 3% |
| 0 | append | 1.6 | 4 | 0 | 0 | 0 | 0 | 0 | 1.25 | 1.55 | 1.2 | 3% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 1.2 | 5 | 0 | 22 | 0 | 0 | 0 | 1.00 | 1.03 | 1.0 | 2% |

Totals over all stages: input 43 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

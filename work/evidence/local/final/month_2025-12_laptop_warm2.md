Application `local-1797498304447` (kk-rebuild-2025-12), wall 122.9 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 19.7 | 8 | 0 | 245 | 262 | 0 | 0 | 10.66 | 11.19 | 1.1 | 23% |
| 7 | overwrite | 17.7 | 5 | 0 | 262 | 0 | 0 | 0 | 15.90 | 16.17 | 1.0 | 19% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 14.9 | 8 | 15 | 0 | 245 | 0 | 0 | 7.56 | 14.65 | 1.9 | 15% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 6.2 | 9 | 0 | 0 | 22 | 0 | 0 | 2.53 | 3.32 | 1.3 | 7% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 5.2 | 4 | 0 | 6 | 11 | 0 | 0 | 5.03 | 5.13 | 1.0 | 6% |
| 90 | collect | 5.7 | 8 | 0 | 0 | 0 | 0 | 0 | 2.21 | 2.85 | 1.3 | 5% |
| 88 | collect | 5.5 | 8 | 0 | 0 | 1 | 0 | 0 | 2.18 | 2.82 | 1.3 | 5% |
| 10 | collect | 3.1 | 9 | 0 | 0 | 0 | 0 | 0 | 1.16 | 1.91 | 1.6 | 3% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 5.1 | 8 | 0 | 0 | 6 | 0 | 0 | 1.56 | 5.01 | 3.2 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 2.5 | 5 | 0 | 22 | 0 | 0 | 0 | 2.20 | 2.22 | 1.0 | 2% |
| 0 | append | 2.3 | 4 | 0 | 0 | 0 | 0 | 0 | 1.73 | 2.13 | 1.2 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 1.9 | 9 | 2 | 0 | 2 | 0 | 0 | 0.68 | 0.91 | 1.3 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

Application `local-1797257117462` (kk-rebuild-2025-12), wall 135.1 s, 88 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 25.8 | 32 | 0 | 728 | 795 | 0 | 0 | 2.88 | 5.29 | 1.8 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 21.9 | 16 | 33 | 0 | 728 | 0 | 0 | 4.16 | 15.08 | 3.6 | 19% |
| 7 | overwrite | 23.8 | 5 | 0 | 795 | 0 | 0 | 0 | 17.29 | 17.63 | 1.0 | 18% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 8.2 | 28 | 0 | 0 | 68 | 0 | 0 | 0.99 | 2.37 | 2.4 | 7% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 4.5 | 4 | 0 | 25 | 32 | 0 | 0 | 4.42 | 4.51 | 1.0 | 4% |
| 88 | collect | 4.4 | 20 | 0 | 0 | 4 | 0 | 0 | 0.73 | 1.74 | 2.4 | 4% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 5.1 | 16 | 0 | 0 | 19 | 0 | 0 | 0.83 | 3.48 | 4.2 | 4% |
| 10 | collect | 3.6 | 28 | 0 | 0 | 0 | 0 | 0 | 0.35 | 1.39 | 3.9 | 3% |
| 90 | collect | 4.4 | 20 | 0 | 0 | 0 | 0 | 0 | 0.72 | 1.47 | 2.1 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 3.1 | 5 | 0 | 68 | 0 | 0 | 0 | 2.46 | 2.57 | 1.0 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 1.9 | 28 | 2 | 0 | 6 | 0 | 0 | 0.16 | 0.82 | 5.2 | 2% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.22 | 1.58 | 1.3 | 1% |

Totals over all stages: input 37 MiB, shuffle read 1,666 MiB, shuffle write 1,666 MiB, spill memory 0 MiB, spill disk 0 MiB.

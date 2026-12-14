Application `local-1797257919997` (kk-rebuild-2025-12), wall 135.4 s, 88 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 26.1 | 32 | 0 | 728 | 795 | 0 | 0 | 2.93 | 5.31 | 1.8 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 21.5 | 16 | 33 | 0 | 728 | 0 | 0 | 4.17 | 14.76 | 3.5 | 19% |
| 7 | overwrite | 21.6 | 5 | 0 | 795 | 0 | 0 | 0 | 16.02 | 17.09 | 1.1 | 17% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 9.7 | 28 | 0 | 0 | 68 | 0 | 0 | 1.08 | 2.70 | 2.5 | 8% |
| 87 | collect | 5.1 | 20 | 0 | 0 | 4 | 0 | 0 | 0.95 | 2.03 | 2.1 | 5% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 4.8 | 4 | 0 | 25 | 32 | 0 | 0 | 4.58 | 4.75 | 1.0 | 4% |
| 89 | collect | 4.0 | 20 | 0 | 0 | 0 | 0 | 0 | 0.58 | 1.63 | 2.8 | 3% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 4.5 | 16 | 0 | 0 | 19 | 0 | 0 | 0.68 | 3.16 | 4.7 | 3% |
| 10 | collect | 3.5 | 28 | 0 | 0 | 0 | 0 | 0 | 0.38 | 1.35 | 3.6 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 2.5 | 5 | 0 | 68 | 0 | 0 | 0 | 2.18 | 2.31 | 1.1 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 1.8 | 28 | 2 | 0 | 6 | 0 | 0 | 0.16 | 0.82 | 5.0 | 2% |
| 0 | append | 1.7 | 4 | 0 | 0 | 0 | 0 | 0 | 1.35 | 1.55 | 1.1 | 1% |

Totals over all stages: input 37 MiB, shuffle read 1,666 MiB, shuffle write 1,666 MiB, spill memory 0 MiB, spill disk 0 MiB.

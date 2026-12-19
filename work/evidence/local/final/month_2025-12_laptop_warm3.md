Application `local-1797498462315` (kk-rebuild-2025-12), wall 111.8 s, 89 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 17.1 | 8 | 0 | 245 | 262 | 0 | 0 | 9.18 | 10.10 | 1.1 | 22% |
| 7 | overwrite | 14.8 | 5 | 0 | 262 | 0 | 0 | 0 | 12.69 | 12.96 | 1.0 | 17% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 14.5 | 8 | 15 | 0 | 245 | 0 | 0 | 7.35 | 14.27 | 1.9 | 16% |
| 41 | $anonfun$withThreadLocalCaptured$2 | 6.7 | 9 | 0 | 0 | 22 | 0 | 0 | 2.02 | 3.88 | 1.9 | 7% |
| 20 | $anonfun$withThreadLocalCaptured$2 | 4.7 | 4 | 0 | 6 | 11 | 0 | 0 | 4.55 | 4.62 | 1.0 | 6% |
| 87 | collect | 6.2 | 8 | 0 | 0 | 1 | 0 | 0 | 2.13 | 3.12 | 1.5 | 6% |
| 89 | collect | 5.7 | 8 | 0 | 0 | 0 | 0 | 0 | 2.05 | 2.84 | 1.4 | 5% |
| 10 | collect | 3.3 | 9 | 0 | 0 | 0 | 0 | 0 | 1.15 | 2.12 | 1.8 | 4% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 4.3 | 8 | 0 | 0 | 6 | 0 | 0 | 1.76 | 4.01 | 2.3 | 3% |
| 45 | $anonfun$withThreadLocalCaptured$2 | 2.1 | 5 | 0 | 22 | 0 | 0 | 0 | 1.81 | 1.88 | 1.0 | 2% |
| 0 | append | 2.0 | 4 | 0 | 0 | 0 | 0 | 0 | 1.52 | 1.83 | 1.2 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 1.8 | 9 | 2 | 0 | 2 | 0 | 0 | 0.50 | 0.95 | 1.9 | 2% |

Totals over all stages: input 29 MiB, shuffle read 554 MiB, shuffle write 554 MiB, spill memory 0 MiB, spill disk 0 MiB.

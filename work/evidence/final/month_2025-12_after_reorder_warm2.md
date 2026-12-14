Application `local-1797237500247` (kk-rebuild-2025-12), wall 102.2 s, 67 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 70 | $anonfun$withThreadLocalCaptured$2 | 12.3 | 123 | 6 | 0 | 0 | 0 | 0 | 0.35 | 1.69 | 4.9 | 16% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 11.6 | 8 | 0 | 245 | 262 | 0 | 0 | 6.78 | 7.60 | 1.1 | 15% |
| 72 | $anonfun$withThreadLocalCaptured$2 | 9.7 | 123 | 6 | 0 | 6 | 0 | 0 | 0.28 | 0.77 | 2.7 | 12% |
| 2 | collect | 10.2 | 8 | 15 | 0 | 0 | 0 | 0 | 5.20 | 9.89 | 1.9 | 11% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 8.8 | 8 | 15 | 0 | 245 | 0 | 0 | 3.53 | 8.63 | 2.4 | 9% |
| 17 | overwrite | 8.4 | 5 | 0 | 262 | 0 | 0 | 0 | 6.33 | 6.60 | 1.0 | 9% |
| 6 | collect | 3.4 | 8 | 0 | 0 | 0 | 0 | 0 | 2.62 | 3.25 | 1.2 | 4% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.1 | 9 | 0 | 0 | 22 | 0 | 0 | 1.25 | 1.49 | 1.2 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 2.0 | 4 | 0 | 6 | 11 | 0 | 0 | 1.94 | 2.03 | 1.0 | 3% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 1.7 | 9 | 0 | 0 | 1 | 0 | 0 | 0.71 | 0.92 | 1.3 | 2% |
| 0 | append | 1.8 | 4 | 0 | 0 | 0 | 0 | 0 | 1.40 | 1.69 | 1.2 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 1.8 | 8 | 0 | 0 | 6 | 0 | 0 | 0.75 | 1.68 | 2.2 | 2% |

Totals over all stages: input 45 MiB, shuffle read 564 MiB, shuffle write 564 MiB, spill memory 0 MiB, spill disk 0 MiB.

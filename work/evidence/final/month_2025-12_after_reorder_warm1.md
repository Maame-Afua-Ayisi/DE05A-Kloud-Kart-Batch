Application `local-1797237370709` (kk-rebuild-2025-12), wall 119.5 s, 67 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 72 | $anonfun$withThreadLocalCaptured$2 | 17.8 | 123 | 6 | 0 | 0 | 0 | 0 | 0.53 | 1.52 | 2.9 | 19% |
| 70 | $anonfun$withThreadLocalCaptured$2 | 13.2 | 123 | 6 | 0 | 6 | 0 | 0 | 0.37 | 1.39 | 3.8 | 14% |
| 14 | $anonfun$withThreadLocalCaptured$2 | 11.6 | 8 | 0 | 245 | 262 | 0 | 0 | 6.59 | 7.11 | 1.1 | 13% |
| 2 | collect | 11.6 | 8 | 15 | 0 | 0 | 0 | 0 | 6.27 | 11.15 | 1.8 | 11% |
| 12 | $anonfun$withThreadLocalCaptured$2 | 10.9 | 8 | 15 | 0 | 245 | 0 | 0 | 4.51 | 10.71 | 2.4 | 9% |
| 17 | overwrite | 9.7 | 5 | 0 | 262 | 0 | 0 | 0 | 7.50 | 7.86 | 1.0 | 9% |
| 6 | collect | 4.3 | 8 | 0 | 0 | 0 | 0 | 0 | 3.23 | 3.98 | 1.2 | 4% |
| 38 | $anonfun$withThreadLocalCaptured$2 | 3.5 | 9 | 0 | 0 | 22 | 0 | 0 | 1.54 | 2.06 | 1.3 | 4% |
| 26 | $anonfun$withThreadLocalCaptured$2 | 2.2 | 4 | 0 | 6 | 11 | 0 | 0 | 2.08 | 2.14 | 1.0 | 2% |
| 0 | append | 1.8 | 4 | 0 | 0 | 0 | 0 | 0 | 1.45 | 1.74 | 1.2 | 2% |
| 22 | $anonfun$withThreadLocalCaptured$2 | 2.4 | 8 | 0 | 0 | 6 | 0 | 0 | 1.01 | 2.19 | 2.2 | 2% |
| 71 | $anonfun$withThreadLocalCaptured$2 | 1.5 | 8 | 0 | 0 | 4 | 0 | 0 | 0.67 | 0.86 | 1.3 | 1% |

Totals over all stages: input 45 MiB, shuffle read 564 MiB, shuffle write 564 MiB, spill memory 0 MiB, spill disk 0 MiB.

Application `local-1797257447114` (kk-rebuild-2025-12), wall 131.3 s, 88 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | $anonfun$withThreadLocalCaptured$2 | 25.2 | 32 | 0 | 728 | 795 | 0 | 0 | 2.89 | 4.97 | 1.7 | 24% |
| 2 | $anonfun$withThreadLocalCaptured$2 | 22.0 | 16 | 33 | 0 | 728 | 0 | 0 | 4.22 | 14.60 | 3.5 | 19% |
| 7 | overwrite | 21.4 | 5 | 0 | 795 | 0 | 0 | 0 | 16.14 | 17.57 | 1.1 | 18% |
| 40 | $anonfun$withThreadLocalCaptured$2 | 7.6 | 28 | 0 | 0 | 68 | 0 | 0 | 0.91 | 1.99 | 2.2 | 7% |
| 90 | collect | 4.9 | 20 | 0 | 0 | 4 | 0 | 0 | 0.88 | 1.74 | 2.0 | 4% |
| 88 | collect | 4.9 | 20 | 0 | 0 | 0 | 0 | 0 | 0.70 | 2.22 | 3.2 | 4% |
| 19 | $anonfun$withThreadLocalCaptured$2 | 4.3 | 4 | 0 | 25 | 32 | 0 | 0 | 4.30 | 4.30 | 1.0 | 4% |
| 16 | $anonfun$withThreadLocalCaptured$2 | 4.4 | 16 | 0 | 0 | 19 | 0 | 0 | 0.61 | 3.26 | 5.3 | 3% |
| 10 | collect | 3.2 | 28 | 0 | 0 | 0 | 0 | 0 | 0.34 | 1.19 | 3.5 | 3% |
| 43 | $anonfun$withThreadLocalCaptured$2 | 3.3 | 5 | 0 | 68 | 0 | 0 | 0 | 2.23 | 2.55 | 1.1 | 2% |
| 15 | $anonfun$withThreadLocalCaptured$2 | 2.0 | 28 | 2 | 0 | 6 | 0 | 0 | 0.12 | 1.11 | 9.4 | 2% |
| 0 | append | 1.9 | 4 | 0 | 0 | 0 | 0 | 0 | 1.39 | 1.75 | 1.3 | 1% |

Totals over all stages: input 37 MiB, shuffle read 1,666 MiB, shuffle write 1,666 MiB, spill memory 0 MiB, spill disk 0 MiB.

Application `local-1797186643689` (kk-rebuild-full), wall 0.0 s, 9 stages; local mode, 4 CPUs / 6 GB container.

| stage | what | wall s | tasks | input MiB | shuffle read MiB | shuffle write MiB | spill mem MiB | spill disk MiB | task p50 s | task max s | max/p50 | % of executor time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | $anonfun$withThreadLocalCaptured$2 | 125.8 | 64 | 0 | 7,389 | 8,461 | 0 | 0 | 7.54 | 13.46 | 1.8 | 39% |
| 4 | collect | 111.2 | 303 | 23 | 0 | 1 | 0 | 0 | 0.25 | 25.85 | 104.7 | 34% |
| 8 | $anonfun$withThreadLocalCaptured$2 | 86.6 | 303 | 23 | 0 | 7,389 | 0 | 0 | 0.20 | 14.93 | 73.5 | 27% |
| 0 | append | 1.8 | 4 | 0 | 0 | 0 | 0 | 0 | 1.42 | 1.71 | 1.2 | 0% |
| 1 | overwrite | 0.6 | 1 | 0 | 0 | 0 | 0 | 0 | 0.55 | 0.55 | 1.0 | 0% |
| 3 | collect | 0.3 | 1 | 0 | 0 | 0 | 0 | 0 | 0.27 | 0.27 | 1.0 | 0% |
| 6 | collect | 0.3 | 1 | 0 | 1 | 0 | 0 | 0 | 0.25 | 0.25 | 1.0 | 0% |
| 2 | overwrite | 0.1 | 1 | 0 | 0 | 0 | 0 | 0 | 0.11 | 0.11 | 1.0 | 0% |
| 7 | $anonfun$withThreadLocalCaptured$2 | 0.0 | 1 | 0 | 0 | 0 | 0 | 0 | 0.03 | 0.03 | 1.0 | 0% |

Totals over all stages: input 45 MiB, shuffle read 7,389 MiB, shuffle write 15,850 MiB, spill memory 0 MiB, spill disk 0 MiB.

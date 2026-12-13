# Runbook §4 rehearsal on lake.kk.order_lines (2026-12-13T21:33:24Z)

## step 1: refs and recent snapshots
|name                |type  |snapshot_id        |max_reference_age_in_ms|
|main                |BRANCH|7474147515061431234|NULL                   |
|fc-2026-09-18-before|TAG   |4540980735588089841|315360000000           |
|fc-2026-09-18-after |TAG   |8719349135403357961|315360000000           |
|cr-2026-12-after    |TAG   |3312313830123642638|315360000000           |
|last-good           |TAG   |7474147515061431234|7776000000             |
|cr-2026-12-before   |TAG   |7020653730022182117|315360000000           |
|committed_at           |snapshot_id        |operation|
|2026-12-13 21:31:29.599|7474147515061431234|overwrite|
|2026-12-13 20:00:25.583|6149937795663361920|overwrite|
|2026-12-13 19:58:39.782|5752549020137049841|overwrite|
current = 7474147515061431234; target = 6149937795663361920 (before drill A's re-run, same data)

## step 2: look before moving
|n      |net          |
|5089479|6358891762.17|
|n      |net          |
|5089479|6358891762.17|

## step 3: roll back (21:34:10)
|previous_snapshot_id|current_snapshot_id|
|7474147515061431234 |6149937795663361920|
|snapshot_id        |committed_at           |
|7474147515061431234|2026-12-13 21:31:29.599|
|x      |n      |net          |
|current|5089479|6358891762.17|

## step 4: ./kk summaries (21:34:39)
[run] summaries-20261213T213445-2cddcd RUNNING scope=all
[run] summaries-20261213T213445-2cddcd SUCCEEDED in 83.8s
|promo_code|net_revenue_ghs|
|BLACKFRI25|17905779.19    |
|FS2603A   |2267005.20     |

## step 6: undo the rollback (21:36:19)
|previous_snapshot_id|current_snapshot_id|
|6149937795663361920 |7474147515061431234|
|n      |net          |
|5089479|6358891762.17|
[run] summaries-20261213T213643-e4071c RUNNING scope=all
[run] summaries-20261213T213643-e4071c SUCCEEDED in 81.4s
|promo_code|net_revenue_ghs|
|BLACKFRI25|17905779.19    |
|FS2603A   |2267005.20     |
|name                |snapshot_id        |
|main                |7474147515061431234|
|fc-2026-09-18-before|4540980735588089841|
|fc-2026-09-18-after |8719349135403357961|
|cr-2026-12-after    |3312313830123642638|
|last-good           |7474147515061431234|
|cr-2026-12-before   |7020653730022182117|
done 21:38:23

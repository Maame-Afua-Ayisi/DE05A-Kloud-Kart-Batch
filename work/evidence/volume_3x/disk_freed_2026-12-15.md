# Disk freed before re-measuring the 3x full rebuild (2026-12-15)

Rule: expire every snapshot of these tables that no branch or tag references (all benchmark and verification repeats).
Kept: main and every tag (last-good, cr-2026-12-before/after, fc-2026-09-18-before/after). Raw exports not touched.

Before: /dev/vda        252G   41G   29G  59% /

- kk.events: expiring 7 snapshots: 1216774198483028094,5844081711254661786,8366391012417626834,5895054499131025642,6567572625345566355,3644804153377506020,7355158285661393432
  deleted data files: 1619                    , manifests: 15                          , manifest lists: 7                           
- kk.order_lines: expiring 7 snapshots: 7442595280852213179,5752549020137049841,6149937795663361920,7474147515061431234,8515341012338929984,4397238554103646562,5653291573396116856
  deleted data files: 53                      , manifests: 15                          , manifest lists: 7                           
- kk_3x.events: expiring 12 snapshots: 7897411488606337430,1095379545121983553,5878812722880495777,6802669501033263405,5054372355857727838,5616667184837444647,3981110099513897508,6474464605936093316,3794027329699978599,2301790828326223699,959172386272439834,6825003976942364105
  deleted data files: 383                     , manifests: 22                          , manifest lists: 12                          
- kk_3x.order_lines: expiring 11 snapshots: 2519228066005993661,592459338452273039,8422048411444236204,1506919174360557455,4568876887415873914,6470506805871921595,3347073472635166923,3469717835908078478,445128474302463245,8881920036874409424,3924647621951379258
  deleted data files: 11                      , manifests: 21                          , manifest lists: 11                          
After: /dev/vda        252G   33G   37G  47% /
|kk_events|kk_ol  |x3_events|x3_ol   |kk_ev_cr_before|kk_ol_fc_before|
|107493893|5089479|322632715|15270191|107493893      |5089479        |

During the 3x full rebuild (tools/disk_watch.sh, 15-s samples in disk_used_wap_mib.txt): start 32,923 MiB used, peak 61,979 MiB (+29.1 GB, 8.2 GB free at the lowest), 38,400 MiB after the run. The watchdog never had to stop it.

# Data findings: Kloud Kart two-year history

- **Scope:** every raw export the generator wrote for cohort `cohort_1` at scale 1.0. That is 9,229 clickstream files,
  25 order export files, 3 reference/correction files, covering Oct 2024 to Sep 2026.
- **How it was found:** `./kloudkart diagnose` profiled every raw row, so nothing here is sampled. The output is
  `work/evidence/diagnosis/history.json` (634 s run).
- **How the effect was measured:** `work/experiments/impact.py` is a replica of the analyst's report that matches
  the analyst's own CSV exactly (74/74 promotions, 0 differences at scale 0.1). It then fixes one problem at a
  time. The last step equals the published `kk.promo_performance` exactly (0 promotions differ).
  - Evidence: `work/evidence/impact/history.json`, `history_summary.md`, `scale_0.1_replica.json`.
- **Ranking:** by danger, meaning how badly the problem would mislead a decision about promotions if nobody caught it.

## Effect on the promotion report, all 74 promotions together

| Step (cumulative) | views | cart adds | purchases | orders | revenue (GHS) | promos changed |
|---|---|---|---|---|---|---|
| A. Analyst's script as written | 1,924,257 | 264,640 | 372,519 | 180,607 | 450,929,603 | - |
| B. + both storefronts' event names (F1) | +3,623,844 | +497,202 | 0 | 0 | 0 | 43 |
| C. + re-sent duplicate events removed (F7) | 0 | 0 | 0 | 0 | 0 | 0 |
| D. + latest export of each order line only (F2) | 0 | 0 | 0 | -472 | -40,721,448 | 4 |
| E. + app one-hour payment lag removed (F3) | 0 | 0 | 0 | +21,855 | +52,544,286 | 43 |
| F. + returned orders not counted as sales (F5) | 0 | 0 | 0 | -6,358 | -14,728,096 | 74 |
| G. + Finance discount corrections (F4) | 0 | 0 | 0 | 0 | -307,126 | 1 |
| **Published (= G)** | **5,548,101** | **761,842** | **372,519** | **195,632** | **447,717,219** | |

The total revenue moves by under 1%, which hides how much individual promotions move. Black Friday 2025 drops from
GHS 37.0M to 17.9M (−51.7%). FS2511C drops 45%, FS2601C rises 29.5%, FS2602C rises 35.8%. 43 of 74 promotions
show 0 views in the current report. The per-promotion table is in `work/evidence/impact/history_summary.md`.

## Findings, most dangerous first

### F1. The storefront switch renamed the events. Critical.

- **What:** On 13 Jul 2025 the platform replaced the legacy storefront.
  - The legacy names `page_view` / `cart_add` became `view` / `add_to_cart`. The legacy store had 26,462,803
    page_view rows; the new platform has 54,353,439 view and 7,415,279 add_to_cart rows.
  - Other changes at the switch:
    - timestamps went from local wall-clock to UTC;
    - price went from cedis (double) to pesewas (integer);
    - anonymous visitors went from null to customer 0;
    - an `app_version` column was added.
- **Detected:** value counts of `event_type` by source system; footer comparison of the two file families
  (`work/pipeline/kloudkart/ingest/contracts.py`).
- **Effect:** The current report counts only the legacy names. Every promotion after the switch, 43 of 74,
  shows **0 views and 0 cart adds**, so the funnel and view-to-buy ratio are blank for the whole platform era.
  Fixing it adds 3.62M views and 0.50M cart adds inside promotion windows.
- **Handled:**
  - Both vocabularies map onto one: `view`, `cart_add`, `search`, `wishlist`, `purchase`.
  - The raw value is kept for lineage in the pipeline's read stage.
  - An unknown event name **stops the run** before anything is written (preflight; unit test
    `test_unknown_event_type_stops_the_run`).

### F2. November 2025 was exported twice. Critical for Black Friday.

- **What:**
  - 220,811 order lines of November 2025 appear in both the 2025-12-02 export and the 2026-01-05 re-export.
  - 31,012 of them changed status between the two, always from `pending` to final (the re-export says 199,934
    delivered, 13,212 cancelled, 7,665 returned).
  - No other value changed.
- **Detected:** duplicate `(order_id, line_no)` keys across export folders, then comparing the copies column by column.
- **Effect:**
  - Counting both copies overstates revenue by GHS 40.7M across 4 promotions.
  - **Black Friday 2025 shows GHS 37.0M instead of 17.9M**, so the biggest promotion of the year looks twice as good
    as it was.
  - Keeping the first copy instead would leave 31,012 lines stuck at "pending".
- **Handled:** the latest export of each line wins. `superseded_copies` records how many older copies were replaced
  (ADR 0003).

### F3. App payments were recorded one hour late for 14 months. High.

- **What:**
  - From 1 Mar 2025 to 30 Apr 2026, app orders were stamped about one hour after the customer's purchase event.
    Order minus purchase time was p01/p50/p99 = 3,605/3,624/3,658 s, against 5/24/58 s before and after, and on web
    and WhatsApp throughout.
  - This affects 724,621 orders (1,274,179 curated order lines).
- **Detected:** joining every order to its own purchase event (all orders have one) and profiling the gap by
  channel and month.
- **Effect:**
  - Flash sales last two hours, so an hour's shift pushes about half of the app orders out of their own promotion
    window and into the next hours.
  - Fixing it puts **21,855 orders and GHS 52.5M back into the promotion windows** they belong to, across 43
    promotions.
- **Handled:**
  - **Per order**, not by date. An app order is moved back one hour only if its own purchase event is
    3,600 ± 600 s earlier.
  - A rule based on dates alone would wrongly move 27 genuine orders placed in the first hour of 1 May 2026.
  - The recorded time is kept in `order_ts_recorded`, and the line is marked `gateway_shift_fixed`.
  - Any other unexplained gap over 5 minutes **stops the run** (unit tests cover shifted, normal and boundary cases).

### F4. FS2603A app orders lost their discount. High for one promotion and for trust.

- **What:** In the 17 Mar 2026 Fashion flash sale (18:00–20:00), all 1,884 app lines were exported with a
  discount of 0.00. Finance's correction list gives the right discounts: GHS 347,582.51 in total.
- **Detected:** promotion-coded lines with zero discount, grouped by channel (only this promotion and channel);
  matched 1,884/1,884 to the correction list.
- **Effect:**
  - Revenue for FS2603A was overstated. Published net revenue drops by GHS 307,126; the rest of the GHS 347,582.51
    falls on lines that were later cancelled or returned, which are not counted as sales anyway.
  - Time travel shows FS2603A at GHS 2,574,131 net before the correction and 2,267,005 after (tags
    `fc-2026-09-18-before/-after`).
  - The promotion still pays for itself.
- **Handled:**
  - Corrections are applied from Finance's list. The exported discount is kept beside the effective one.
  - Every corrected line carries its reason (change request CR-1).
  - The correction is re-applied automatically by any rebuild (ADR 0003).

### F5. Returned orders counted as sales. Medium.

- **What:** 158,437 curated lines (GHS 185.6M) are `returned`. The current report drops `cancelled` but keeps
  `returned`.
- **Effect:** GHS 14.7M of promotion revenue was counted for goods that came back. It affects all 74 promotions.
- **Handled:** `counts_as_sale` = status not in (cancelled, returned). Returned lines stay in the table, flagged.

### F6. Recent orders are still "pending". Medium; a standing risk, not an error.

- **What:**
  - About 70% of lines are `pending` when an order is 2–6 days older than its export; 0% when it is 7 or more days
    older.
  - In the curated table, 554,092 lines (GHS 698.4M) still carry the status from their only export.
- **Effect:**
  - Some of these will become cancelled or returned. November 2025 is the only month with a second export. Of its
    31,012 lines that were pending at first, the re-export shows 28,123 delivered (90.7%), 1,751 cancelled (5.6%)
    and 1,138 returned (3.7%). So about 1 pending line in 11 does not end as a sale.
  - Promotions in the most recent weeks are therefore overstated until the next export arrives.
- **Handled:**
  - Pending counts as a sale, because it is not yet cancelled. The share is reported here so the most recent
    promotions are read with care.
  - A later export replaces the status automatically (F2 rule).

### F7. One day of platform data was sent twice. Low for promotions, high for daily trends.

- **What:** `ingest_date=2026-02-16/part-00001-resend.parquet` repeats 429,495 events: 124 from 9 Feb, 141,611 from
  10 Feb, 142,290 from 11 Feb, 145,180 from 12 Feb and 290 from 13 Feb 2026. Every copy is identical to its original
  (0 differ).
- **Effect:** No promotion window falls on those days, so promotion results do not change (step C = 0).
  Daily figures, however, would double. Raw data shows 10 Feb with 283,530 events against 141,919 real ones,
  and the same for 11 and 12 Feb. Any daily or weekly trend, and any comparison day picked from these dates, would
  be wrong.
- **Handled:** one row per `event_id` is kept, deterministically (ADR 0003). Reconciliation:
  raw 107,923,388 = curated 107,493,893 + duplicates 429,495.

### F8. Prices changed unit at the switch. Low for the current report, critical for anything using prices.

- **What:** platform prices are integer pesewas (`price_pesewas` 2399 for a 23.99 GHS product). Legacy prices are
  cedis.
- **Effect:** The analyst's report does not use event prices, so it is unaffected today. Any average "price shown"
  across the switch would be 100× too high for the platform era.
- **Handled:**
  - Converted to cedis, exactly, as decimal.
  - Preflight checks the median price against the list price per arrival folder. A unit change outside 0.5–1.05
    **stops the run** (unit test `test_price_unit_change_stops_the_run`).

### F9. Customer identity changed format. Low today, high for customer analysis.

- **What:**
  - Anonymous visitors: 11,048,623 legacy events have a null customer; 22,725,749 platform events use customer 0.
  - Orders: customer is digits in legacy exports (1,594,772 lines) and `C0000123` text in platform exports
    (3,715,518 lines).
- **Effect:**
  - Counted naively, customer 0 would be the "biggest customer" with 22.7M events.
  - Order and event customers would not join across the switch.
- **Handled:**
  - Anonymous is null everywhere.
  - Platform ids are parsed to the same number (`^C(\d{7,})$`). Anything that does not parse stops the run.
  - The raw text is kept for lineage.

### F10. Events arrive late. Low, but it breaks month-by-month processing.

- **What:**
  - Platform events arrive 0–7 days after they happen: 62.9M on the same day, 7.9M one day late, 124 seven days late.
  - Legacy monthly folders hold 158,061 events from the previous month.
  - In total, 503,672 events sit in a later month's folder.
- **Effect:** A month rebuilt from its own folders only would miss up to 0.5M events, and the next month's rebuild
  would never pick them up.
- **Handled:**
  - A month's rebuild reads arrivals up to `KK_LATE_DAYS` (7) days after it ends and keeps events by event time.
  - Preflight stops the run if anything arrives later than that.
  - Verified: reprocessing 2025-11, 2026-03, 2026-04 and 2026-09 left every row identical
    (`work/evidence/month_reprocess/`).

### F11. One account is a reseller. Context, not an error.

- **What:** Customer 100001 has 37,135 lines with an average quantity of 109.9 (maximum 200). Every other customer
  has at most 7 units on a line.
- **Effect:** This account is 35.4% of all counted sales, and 34.9% of promotion-coded sales. Its share is not
  higher in promotions, so it does not distort promotion lifts. It does inflate any "average basket" figure.
  It reaches 56.6% of FS2602A's revenue.
- **Handled:** kept and flagged `is_bulk_buyer`. Its revenue is shown separately per promotion
  (`bulk_buyer_net_ghs`).

### F12. Free gifts are zero-priced lines. Context.

- **What:** 11,637 `FREEGIFT` lines priced at 0.00. These are the only lines whose price differs from the list price.
- **Effect:**
  - No revenue, so not an error.
  - They are a real cost: GHS 739,557 at list price inside promotion windows. A report that ignores them overstates
    what a promotion earned.
- **Handled:** kept, flagged `is_free_gift`. Their list value is subtracted in the "pays for itself" test.

### F13. The storefront was dark for two days at the switch. Context for baselines.

- **What:** 12–13 Jul 2025 have 258 and 87 events, against a normal day of about 150,000.
- **Effect:** Used as a comparison day, either would make any promotion look enormous.
- **Handled:** a comparison day must have at least 20% of the median day's events. "Has events" is not enough,
  since both days have some (ADR 0005).

### F14. Finance's list contains rows that cannot be applied. Low.

- **What:** 2 exact repeats, and 5 "customer complaint refund" rows for orders that do not exist (`KK-94277295`,
  `KK-97696443`, `KK-97820888`, `KK-92266425`, `KK-91950602`; GHS 1,136 together).
- **Handled:** loaded with outcomes `duplicate_row` and `no_such_order_line` and not applied. They should be returned
  to Finance, because the refunds may concern real orders under different ids.

## Things that look wrong but are not (decoys)

| Looks like | Checked how | Conclusion |
|---|---|---|
| 5.4M events from **Lagos**, a city outside Ghana | city counts; behaviour per city | Real cross-border shoppers. Kept; no rule removes them |
| A **time-zone** error between the two storefronts | hour-of-day profile per storefront | Identical profiles. Ghana is UTC+0 with no daylight saving, so local and UTC times agree. Converted explicitly anyway |
| 113 events **before** Oct 2024 and 470 **after** Sep 2026 | event time against window | Late-night edges of the export window, in real folders. Kept (curated total equals the generator's own event count) |
| Prices **below list** (p01 0.60–0.70 of list) | price/list ratio; never above list | Discounted prices shown to shoppers. Fine |
| 6,751,325 **searches with no product** | event type | Searches are not about one product. Expected |
| **Tiny files**: 8,832 microbatch files under 1 MB | file inventory | A performance problem, not a data problem (runtime_report) |
| **Huge days** (Black Friday, Dec 2025 at 6.79M events) | events per day | Real demand. A performance concern (skew), not an error |
| 11,643 orders with **twice as many purchase events as lines** | events per order against lines per order, raw vs curated | Only in raw data: these are F7's re-sent purchase events. In curated data every order's purchase events equal its lines |

## Reconciliation: every raw row

The full rebuild records this in `kk.reconciliation`, and the run stops if it does not balance. Run evidence:
`work/evidence/final/full_warm3_recon.txt`: the final full rebuild with the final code. It gives the same figures
as the first build (`work/evidence/runs/full_v1_first.log`) and the other final runs.

| Source | Raw rows (file footers) | Curated | Removed, with reason | Changed and kept |
|---|---|---|---|---|
| Clickstream | 107,923,388 | 107,493,893 | 429,495 duplicate `event_id` (re-send file, F7) | 0 |
| Order lines | 5,310,290 | 5,089,479 | 220,811 older export of a re-exported line (F2) | 1,274,179 time moved back 1 h (F3); 1,884 Finance correction (F4) |
| Finance corrections | 1,891 | 1,884 applied | 2 duplicate rows; 5 no such order line (F14) | n/a |
| Products / promotions | 1,200 / 74 | 1,200 / 74 | 0 | 0 |

- **Unexplained:** zero rows unaccounted for.
- **Checks that are zero by rule:**
  - order lines with no purchase event: 0;
  - unexplained order-to-purchase gaps: 0;
  - unknown products: 0;
  - unknown event names: 0;
  - corrected lines without a reason: 0.
- **Cross-check:** curated events = 107,493,893, exactly the event total the generator printed for this cohort and
  scale (`work/evidence/generation/history_1.0.log`).

## What could not be verified

- **The generator's "truth".** The generator has an instructor-only truth option, which was not used. The findings
  are therefore established from the data itself, not checked against an answer key.
- **Why the 5 refund corrections fail to match.** We cannot tell whether they are typing errors or orders missing
  from the exports. Finance has to say.
- **How the "pending" lines finally end (F6).** Only a future export can show this. The November 2025 re-export is
  the only evidence of the usual outcome.

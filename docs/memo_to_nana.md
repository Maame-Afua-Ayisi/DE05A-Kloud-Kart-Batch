# Memo: Did our promotions work? What two years of history say

**To:** Nana, Kloud Kart · **From:** Data engineering · **Date:** 13 December 2026

## The short answer

**Yes. All 74 promotions since October 2024 brought in more money than the same hours on ordinary days, after
paying for the discounts and free gifts.** But the report you have been using got many of them badly wrong, in both
directions. Decisions based on it should be revisited.

## What was wrong with the old report

It compared promotions with nothing, could no longer process two years of data, and was misled by these problems
in the records:

| Problem | Effect on the numbers |
|---|---|
| The new storefront (July 2025) names shopper actions differently | 43 of 74 promotions showed **zero visitors** |
| November 2025's orders were sent to us twice | **Black Friday 2025 looked twice its size**: GHS 37.0M reported, GHS 17.9M real |
| For 14 months, app orders were time-stamped an hour late | 21,855 orders (GHS 52.5M) fell outside the two-hour sales they belonged to |
| Returned goods were counted as sales | GHS 14.7M of promotion revenue that came back |
| The 17 March 2026 fashion sale's app discounts were not recorded | Revenue overstated by GHS 0.31M; Finance's corrections fix it |

Per promotion, corrected revenue differs from the old report by **−52% to +40%**:

- Black Friday 2025: −52%.
- November 2025 flash sales: −43% to −45%.
- Several 2025–26 flash sales: +16% to +40%.

## How "did it work" is now measured

Each promotion's hours are compared with the **same hours on the nearest same-weekday ordinary days before and
after it**, in the same category. Days with another promotion, or with the July 2025 outage, are skipped.

A promotion "pays for itself" if its revenue after discounts beats those days by more than the free gifts it gave
away. All 74 do, and each beats even its best comparison day. **This is revenue, not profit**: we have no product
costs.

## Before acting on the numbers

- **One reseller account is 35% of all sales**, in and out of promotions alike. It does not inflate the results,
  but it distorts "average basket". We show it separately.
- **Recent orders are still "pending".** About 1 in 10 later turns out cancelled or returned, so the newest
  promotions will shrink a little.
- **Five Finance refund corrections point to order numbers that do not exist.** Not applied; Finance should check
  them.

## What is now in place

- The two-year history rebuilds from the original exports in about 8 to 9 minutes; one month re-runs in under 1½,
  without touching other months.
- Every original record is either kept or set aside with a stated reason.
- Corrections keep the original value, the corrected value and the reason. Any earlier version can be restored.
- If an export arrives in a new shape, nothing is published until a person has looked at it.
- Adwoa has a ready-made day-by-category summary that answers her 90-day questions in under a tenth of a second.

**If the business grows:** at three times today's data the figures stay correct, but the rebuild takes about
28 minutes, beyond the agreed 20 (measured). A month would take
about 2¼ minutes, inside the agreed 3, also right after a restart. Around twice today's volume we will need more
computing power. We will raise it before then.

## What we recommend

1. Revisit decisions on **Black Friday 2025** and the **November 2025 flash sales**: they were judged on inflated
   numbers.
2. Ask the app team to confirm the one-hour payment delay (March 2025 – April 2026) is fixed for good. We correct
   it, and a run stops if it reappears.
3. Ask Finance to resolve the five unmatched corrections.
4. If profit is the real question, we need product cost data.

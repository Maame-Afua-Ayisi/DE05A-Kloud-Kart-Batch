# ADR-005: Compare each promotion with the same hours on the nearest same-weekday ordinary days

- **Status:** Accepted
- **Date:** 2026-12-13 (month reprocess made to refresh only affected promotions on 2026-12-14)
- **Decision owner:** Maame Ayisi, data engineer (Lab 05A, cohort_1)

## Context

Nana's question is "did the promotion work?". The current report has no comparison at all: it prints the window's
totals, so any two-hour flash sale at 20:00 looks good. The brief asks for each promotion "compared with the same
window on comparable ordinary days, so the lift is visible, not assumed".

A comparison has to survive the weekly cycle (Fridays are not Tuesdays), seasonal drift and two years of growth,
other promotions, and the two dark cut-over days in July 2025 (`docs/data_findings.md` F-13).

Code: `work/pipeline/kloudkart/publish/promo.py`; output `kk.promo_performance` (one row per promotion); unit test
`test_comparison_days_same_weekday_skip_promo_and_dark_days`.

## Decision

We compare each promotion window with the same clock window on its nearest same-weekday ordinary days, 2 before and
2 after (searching up to 8 weeks each way), skipping any day touched by a promotion or with under 20% of the median
day's events, and we publish the average, minimum and maximum of those days beside the window.

What is published per promotion, scoped to the promotion's category (everything for Black Friday):

- views, cart adds, purchases and sessions from curated events; orders, units, gross, discount and net revenue from
  order lines that count as sales and are not free gifts; the reseller's revenue separately (F-11); the list value
  of free gifts given (F-12);
- `incremental_net_revenue_ghs` = window net − average comparison net;
- `pays_for_itself` = window net − comparison net − free-gift value > 0 (net is already after the discount; no
  product costs exist, so this is a revenue test, not a profit test);
- `beats_every_comparison_day`, so a lift smaller than ordinary day-to-day variation is visible;
- store-wide and whole-day figures with their baselines, to show whether the gain came out of other categories or
  hours.

## Alternatives considered

### Alternative A: The week before only

- **How it would work:** Same hours, same weekday, one week earlier.
- **Why it is attractive:** Simple to explain and to check.
- **Why rejected:** One day cannot show the spread; it is hit by trends and by any promotion the week before.

### Alternative B: Average of all ordinary days

- **How it would work:** Same hours, every non-promotion day in the history.
- **Why it is attractive:** The most data behind the baseline.
- **Why rejected:** It mixes weekdays and seasons. Black Friday against an average March day is meaningless.

### Alternative C: A statistical model (forecast or regression)

- **How it would work:** Predict the window's expected sales and measure the residual.
- **Why it is attractive:** More defensible in theory; can include holidays and trend.
- **Why rejected:** Nana could not check it, and it is not needed while every promotion beats every one of its
  comparison days. Revisit if lifts become marginal.

## Consequences

- **What this buys:** Same weekday removes the weekly cycle; nearest days keep seasonal drift small; days on both
  sides cancel a steady growth trend. Every input day is published, so anyone can re-check a figure.
- **What this costs:** Promotions at the edges of the history have fewer comparison days: FS2410A and FS2410B have 2
  (no data before October 2024), FS2609B and FS2609C have 3. Their baselines are weaker, and this is visible in
  `comparison_days`.
- **What it costs the client if I am wrong:** If a comparison day is itself unusual (a public holiday next to a
  promotion), that promotion's lift is misstated. No holiday calendar was provided; adding one is the next step.
- **What would make me revisit this:** Lifts close to day-to-day variation, a holiday calendar becoming available,
  or promotions so frequent that same-weekday ordinary days run out within 8 weeks.

## What this survives

- **The full history:** every one of the 74 promotions pays for itself and beats every comparison day; FS2603A, the
  corrected Fashion sale, earned GHS 2.27M net against GHS 0.11M. A window with no uplift would fail the test, but
  none occurs in this history; the result matches step G of the impact waterfall in `docs/data_findings.md`.
- **The dark cut-over days:** 12–13 Jul 2025 had 258 and 87 events; "has events" would have kept them as baselines,
  the 20% rule skips them.
- **Month reprocessing.** A promotion's row depends only on its window and comparison days, so a month reprocess
  recomputes only promotions whose days fall in that month (8 of 74 for 2025-12) and MERGEs them. It falls back to a
  full refresh if `promotions` or `products` changed (`kk.reference-fingerprint`) or if the fact tables moved by more
  than that one commit (`kk.input-snapshots`). At 1× and 3× the result equals a fresh full build in all 74 rows
  (`work/evidence/promo_refresh/`), and the month took 105.4 → 80.3 s at 1×, 220.8 → 160.3 s at 3×. If a change
  were ever missed, `./kloudkart summaries` repairs the table in one run.

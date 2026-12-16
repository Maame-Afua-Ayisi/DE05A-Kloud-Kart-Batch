# ADR 0005: What a promotion is compared against

- **Status:** Accepted (2026-12-13)
- **Code:** `work/pipeline/kloudkart/publish/promo.py`; unit test `test_comparison_days_same_weekday_skip_promo_and_dark_days`
- **Output:** `kk.promo_performance` (one row per promotion)

## Context

Nana's question is "did the promotion work?". The current report has no comparison at all. It prints the
promotion window's totals, so any two-hour flash sale at 20:00 looks good.

To answer the question, the promotion window has to be compared with the **same hours on comparable ordinary days**.
The comparison has to survive four things:

- the weekly cycle (Fridays are not Tuesdays);
- seasonal drift and two years of growth;
- other promotions;
- the two dark cut-over days (F13).

## Decision

**Comparison days.** For each promotion we take the nearest **same-weekday** days: 2 before and 2 after,
searching up to 8 weeks each way. A day is skipped if:

- any promotion touches it, or
- the store did not trade normally, meaning fewer than 20% of the median day's events (F13 shows "has events" is the
  wrong test).

The reasoning for each part:

- Same weekday removes the weekly cycle.
- Nearest days keep seasonal drift small.
- Days on both sides cancel a steady growth trend.

**Same clock window.** On each comparison day we take the same local start time and the same length as the
promotion window.

**Metrics.** For the window and for the average of the comparison days:

- views, cart adds, purchases and sessions, from curated events;
- orders, units, gross, discount and net revenue, from curated order lines that count as sales and are not free
  gifts;
- revenue from the bulk buyer, shown separately (F11);
- the list value of free gifts given (F12).

The scope is:

- for a category promotion, that category only (`category = promotion category`);
- for an `ALL` promotion (Black Friday), everything.

**Verdicts** published with the numbers:

- `incremental_net_revenue_ghs` = window net revenue − average comparison net revenue.
- `pays_for_itself` = window net − comparison net − free-gift value > 0.
  - Net is already after the discount, so the discount is paid for.
  - Profit margins are not in the data, so this is a revenue test, not a profit test.
- `beats_every_comparison_day`: the window beats the best comparison day, not only the average. The minimum and
  maximum are published, so a lift smaller than ordinary day-to-day variation is visible.
- Store-wide and whole-day figures (`store_net_revenue_ghs`, `day_net_revenue_ghs` and their baselines) show
  whether the category's gain came out of other categories or other hours.

## Alternatives rejected

- **The week before only.** It is hit by trends and by promotions the week before. With one day, the spread cannot
  be judged.
- **Average of all non-promotion days.** It mixes weekdays and seasons. Black Friday against an average March day
  is meaningless.
- **A statistical model** (forecast or regression). It is more defensible in theory, but Nana could not check it.
  It is also not needed when lifts are this large: every promotion beats every one of its comparison days.
  Revisit if lifts become marginal.

## Consequences and limits

- 4 promotions have fewer than 4 comparison days because they sit at the edges of the history:
  - FS2410A and FS2410B have 2 (no data before October 2024);
  - FS2609B and FS2609C have 3.
  Their baselines are weaker, and this is visible in `comparison_days`.
- Every promotion currently "pays for itself" and beats every comparison day.
  - Promotion windows earn many times what the same hours earn on ordinary days: FS2603A earned GHS 2.27M net
    against GHS 0.11M.
  - A window with no uplift would fail the test, but none occurs in this history, so that case has not been seen on
    real data. The test is a plain comparison with no tuning knobs, and it was checked against step G of the impact
    waterfall (data_findings).
- **Cost if wrong:**
  - If the comparison days are themselves unusual, for example a holiday next to a promotion, the lift is
    misstated for that promotion.
  - The published comparison days and min/max let anyone check. A holiday calendar would be the next improvement;
    none was provided.

## Addendum 2026-12-14: refreshing only the promotions a month can change

A promotion's row depends only on its window days and its comparison days, and the comparison days depend only on
the promotion list and the outage days. So a month reprocess can change only the promotions whose window or
comparison days fall in that month. `promo.refresh` now recomputes just those, reading only their days, and MERGEs
the rows into `promo_performance` (8 of 74 promotions for 2025-12). Comparison days are still chosen against all
promotions, so the method above is unchanged.

It falls back to a full refresh unless it can show the shortcut is safe. Two table properties make that check
possible:

- `kk.reference-fingerprint`: a row count and hash of `promotions` and `products`. If either changed, the refresh
  is full.
- `kk.input-snapshots`: the `events` and `order_lines` snapshots of the last refresh. If either table moved by more
  than the one commit this month run made (for example a correction or a rollback in between), the refresh is full.

`./kloudkart summaries` and `./kloudkart corrections` always refresh in full.

- **Evidence:**
  - 1× and 3×: the table after a partial refresh equals a fresh full build in all 74 rows and every column except
    `computed_at`, and equals the table before the reprocess (`work/evidence/promo_refresh/`).
  - Unit tests cover the partial path, both fallbacks, and equality with a full build.
- **Effect:** month reprocess 105.4 → 80.3 s at 1×; at 3×, 220.8 s → 160.3 s warm median (188.9 s after a
  container restart). See runtime report §3 and §6.
- **Cost if wrong:** if a change outside the month could move a promotion's row and the check above did not catch
  it, that row would be stale until the next full refresh. `./kloudkart summaries` repairs that in one run.

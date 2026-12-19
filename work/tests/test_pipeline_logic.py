"""Unit tests for the rules that change Nana's numbers. Each builds tiny raw
exports on disk, in the same layout and physical types the exporters use,
and runs the real readers and curation code over them."""
import datetime as dt
import os
from decimal import Decimal

import pyarrow as pa
import pyarrow.parquet as pq
import pytest
from pyspark.sql import Observation
from pyspark.sql import functions as F

from kloudkart.ingest import contracts, sources
from kloudkart.clean import curate
from kloudkart.publish import promo

UTC = dt.timezone.utc


def ts(s):
    return dt.datetime.fromisoformat(s)


def write(path, table):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    pq.write_table(table, path)


def legacy_events(rows):
    return pa.table({
        "event_id": [r[0] for r in rows], "session_id": ["S1"] * len(rows),
        "customer_id": pa.array([r[1] for r in rows], pa.int64()),
        "product_id": pa.array([r[2] for r in rows], pa.int32()),
        "event_type": [r[3] for r in rows],
        "event_ts": pa.array([ts(r[4]) for r in rows], pa.timestamp("us")),
        "price_ghs": pa.array([r[5] for r in rows], pa.float64()),
        "device": ["android"] * len(rows), "city": ["Accra"] * len(rows),
        "referrer": ["direct"] * len(rows), "order_id": pa.array([None] * len(rows), pa.string())})


def platform_events(rows):
    return pa.table({
        "event_id": [r[0] for r in rows], "session_id": ["s-1"] * len(rows),
        "customer_id": pa.array([r[1] for r in rows], pa.int64()),
        "product_id": pa.array([r[2] for r in rows], pa.int32()),
        "event_type": [r[3] for r in rows],
        "event_ts": pa.array([ts(r[4]).replace(tzinfo=UTC) for r in rows], pa.timestamp("us", tz="UTC")),
        "price_pesewas": pa.array([r[5] for r in rows], pa.int64()),
        "device": ["ios"] * len(rows), "city": ["Kumasi"] * len(rows),
        "referrer": ["google"] * len(rows), "order_id": pa.array([None] * len(rows), pa.string()),
        "app_version": ["5.4.4"] * len(rows)})


def products(spark):
    return spark.createDataFrame([(1, "Phone", "Phones and Accessories", Decimal("100.00")),
                                  (2, "Rice", "Groceries", Decimal("50.00"))],
                                 "product_id int, product_name string, category string, list_price_ghs decimal(12,2)")


@pytest.fixture
def raw_root(tmp_path):
    r = str(tmp_path)
    write(f"{r}/clickstream/year=2025/month=03/part-00000.parquet", legacy_events([
        ("E1", None, 1, "page_view", "2025-03-10 10:00:00", 100.0),
        ("E2", 7, 1, "cart_add", "2025-03-10 10:01:00", 100.0),
        ("E3", 7, None, "search", "2025-03-10 10:02:00", None)]))
    write(f"{r}/clickstream/ingest_date=2026-02-12/part-00000.parquet", platform_events([
        ("ev1", 0, 2, "view", "2026-02-11 09:00:00", 4250),
        ("ev2", 9, 2, "add_to_cart", "2026-02-11 09:05:00", 4250)]))
    # the platform re-sent the same day later
    write(f"{r}/clickstream/ingest_date=2026-02-16/part-00001-resend.parquet", platform_events([
        ("ev1", 0, 2, "view", "2026-02-11 09:00:00", 4250)]))
    return r


def test_both_eras_map_to_one_vocabulary(spark, raw_root):
    df, fam = sources.read_events(spark, raw_root, None, 7)
    got = {r.event_id: r for r in df.collect()}
    assert {got["E1"].event_type, got["E2"].event_type, got["ev2"].event_type, got["E3"].event_type} == \
        {"view", "cart_add", "search"}
    assert got["E1"].customer_id is None and got["ev1"].customer_id is None      # null and 0 both = anonymous
    assert got["ev1"].price_ghs == Decimal("42.50")                              # pesewas -> cedis
    assert got["E1"].price_ghs == Decimal("100.00")
    assert got["E1"].event_ts == dt.datetime(2025, 3, 10, 10, 0)                 # naive Accra == UTC
    assert len(fam["click_legacy"]) == 1 and len(fam["click_platform"]) == 2


def test_resent_duplicate_removed_original_kept(spark, raw_root):
    df, _ = sources.read_events(spark, raw_root, None, 7)
    obs = Observation("t")
    out = curate.curate_events(df, products(spark), obs).collect()
    ids = [r.event_id for r in out]
    assert sorted(ids) == ["E1", "E2", "E3", "ev1", "ev2"]
    assert "resend" not in [r for r in out if r.event_id == "ev1"][0].source_file
    assert obs.get["duplicates_removed"] == 1 and obs.get["rows_in"] == 6


def test_month_scope_reads_late_arrivals_from_next_month(spark, tmp_path):
    r = str(tmp_path)
    write(f"{r}/clickstream/ingest_date=2026-03-02/part-00000.parquet", platform_events([
        ("late", 9, 2, "view", "2026-02-28 23:50:00", 4250), ("mar", 9, 2, "view", "2026-03-01 08:00:00", 4250)]))
    df, _ = sources.read_events(spark, r, "2026-02", 7)
    assert [x.event_id for x in df.collect()] == ["late"]


def test_unknown_event_type_stops_the_run(spark, tmp_path):
    r = str(tmp_path)
    write(f"{r}/clickstream/ingest_date=2026-03-02/part-00000.parquet", platform_events([
        ("x", 9, 2, "add_to_basket", "2026-03-01 08:00:00", 4250)]))
    df, _ = sources.read_events(spark, r, None, 7)
    with pytest.raises(curate.PreflightFailure, match="add_to_basket"):
        curate.preflight_events(df, products(spark), 7)


def test_price_unit_change_stops_the_run(spark, tmp_path):
    r = str(tmp_path)   # same column, same type, but cedis written where pesewas were expected
    write(f"{r}/clickstream/ingest_date=2026-03-02/part-00000.parquet", platform_events([
        ("x", 9, 2, "view", "2026-03-01 08:00:00", 50)]))
    df, _ = sources.read_events(spark, r, None, 7)
    with pytest.raises(curate.PreflightFailure, match="price"):
        curate.preflight_events(df, products(spark), 7)


def test_renamed_or_retyped_column_breaks_the_contract(tmp_path):
    t = platform_events([("x", 9, 2, "view", "2026-03-01 08:00:00", 4250)])
    renamed = t.rename_columns([c if c != "price_pesewas" else "price_ghs" for c in t.column_names])
    write(f"{tmp_path}/a/part-0.parquet", renamed)
    with pytest.raises(contracts.ContractViolation, match="price_pesewas"):
        sources.classify([f"{tmp_path}/a/part-0.parquet"], ["click_legacy", "click_platform"])
    retyped = t.set_column(t.column_names.index("customer_id"), "customer_id",
                           pa.array(["C0000009"], pa.string()))
    write(f"{tmp_path}/b/part-0.parquet", retyped)
    with pytest.raises(contracts.ContractViolation, match="customer_id"):
        sources.classify([f"{tmp_path}/b/part-0.parquet"], ["click_legacy", "click_platform"])


def order_table(rows, platform):
    return pa.table({
        "order_id": [r[0] for r in rows], "line_no": pa.array([r[1] for r in rows], pa.int32()),
        "customer_id": (pa.array([f"C{r[2]:07d}" for r in rows]) if platform
                        else pa.array([r[2] for r in rows], pa.int64())),
        "product_id": pa.array([1] * len(rows), pa.int32()), "quantity": pa.array([2] * len(rows), pa.int32()),
        "unit_price_ghs": pa.array([Decimal("100.00")] * len(rows), pa.decimal128(12, 2)),
        "discount_ghs": pa.array([Decimal(r[3]) for r in rows], pa.decimal128(12, 2)),
        "promo_code": pa.array([None] * len(rows), pa.string()),
        "order_ts": pa.array([ts(r[4]) for r in rows], pa.timestamp("us")),
        "channel": [r[5] for r in rows], "city": ["Accra"] * len(rows), "status": [r[6] for r in rows],
        "exported_at": pa.array([ts(r[7]) for r in rows], pa.timestamp("us"))})


def purchases(spark, rows):
    return spark.createDataFrame([(o, ts(t)) for o, t in rows], "order_id string, purchase_ts timestamp")


NO_CORR = ("order_id string, line_no int, correct_discount_ghs decimal(12,2), raised_on date, "
           "reason string, outcome string")


def test_latest_export_wins_and_gateway_lag_removed(spark, tmp_path):
    r = str(tmp_path)
    write(f"{r}/orders/export_date=2025-12-02/part-00000.parquet", order_table([
        ("KK-1", 1, 5, "0.00", "2025-11-29 11:00:00", "app", "pending", "2025-12-02 02:15:00"),
        ("KK-2", 1, 5, "0.00", "2025-11-29 11:00:00", "web", "delivered", "2025-12-02 02:15:00"),
        ("KK-3", 1, 5, "0.00", "2025-11-29 11:00:00", "app", "delivered", "2025-12-02 02:15:00")], True))
    write(f"{r}/orders/export_date=2026-01-05/part-00000.parquet", order_table([
        ("KK-1", 1, 5, "0.00", "2025-11-29 11:00:00", "app", "delivered", "2026-01-05 02:15:00")], True))
    raw, _ = sources.read_order_lines(spark, r, None)
    pur = purchases(spark, [("KK-1", "2025-11-29 09:59:35"),     # 3,625 s before: gateway lag
                            ("KK-2", "2025-11-29 10:59:35"),     # 25 s: normal
                            ("KK-3", "2025-11-29 10:59:50")])    # app, but no lag (boundary hour case)
    obs = Observation("o")
    out = {x.order_id: x for x in curate.curate_order_lines(
        raw, products(spark), spark.createDataFrame([], NO_CORR), pur, obs).collect()}
    assert out["KK-1"].status == "delivered" and out["KK-1"].superseded_copies == 1
    assert out["KK-1"].order_ts == dt.datetime(2025, 11, 29, 10, 0) and out["KK-1"].gateway_shift_fixed
    assert out["KK-2"].order_ts == dt.datetime(2025, 11, 29, 11, 0)
    assert out["KK-3"].order_ts == dt.datetime(2025, 11, 29, 11, 0) and not out["KK-3"].gateway_shift_fixed
    assert out["KK-1"].customer_id == 5
    assert obs.get["superseded_removed"] == 1 and obs.get["gateway_shift_fixed"] == 1   # surviving copy only
    assert obs.get["unexplained_lag"] == 0


def test_unexplained_order_lag_is_flagged(spark, tmp_path):
    r = str(tmp_path)
    write(f"{r}/orders/export_date=2025-12-02/part-00000.parquet", order_table([
        ("KK-7", 1, 5, "0.00", "2025-11-29 13:00:00", "web", "delivered", "2025-12-02 02:15:00")], False))
    raw, _ = sources.read_order_lines(spark, r, None)
    obs = Observation("u")
    curate.curate_order_lines(raw, products(spark), spark.createDataFrame([], NO_CORR),
                              purchases(spark, [("KK-7", "2025-11-29 10:00:00")]), obs).collect()
    assert obs.get["unexplained_lag"] == 1


def test_correction_replaces_discount_and_keeps_exported_value(spark, tmp_path):
    r = str(tmp_path)
    write(f"{r}/orders/export_date=2026-04-02/part-00000.parquet", order_table([
        ("KK-9", 1, 5, "0.00", "2026-03-05 20:30:00", "web", "delivered", "2026-04-02 02:15:00")], True))
    raw, _ = sources.read_order_lines(spark, r, None)
    corr = spark.createDataFrame([("KK-9", 1, Decimal("40.00"), dt.date(2026, 9, 18), "promo discount missing",
                                   "applied")], NO_CORR)
    row = curate.curate_order_lines(raw, products(spark), corr, purchases(spark, []), Observation("c")).first()
    assert row.discount_exported_ghs == Decimal("0.00") and row.discount_ghs == Decimal("40.00")
    assert row.net_revenue_ghs == Decimal("160.00") and row.correction_raised_on == dt.date(2026, 9, 18)
    assert row.correction_reason == "promo discount missing"


def test_uncorrected_line_has_no_reason(spark, tmp_path):
    r = str(tmp_path)
    write(f"{r}/orders/export_date=2026-04-02/part-00000.parquet", order_table([
        ("KK-8", 1, 5, "0.00", "2026-03-05 20:30:00", "web", "delivered", "2026-04-02 02:15:00")], True))
    raw, _ = sources.read_order_lines(spark, r, None)
    row = curate.curate_order_lines(raw, products(spark), spark.createDataFrame([], NO_CORR),
                                    purchases(spark, []), Observation("n")).first()
    assert row.correction_raised_on is None and row.correction_reason is None


def test_stacked_copies_for_volume_tests_do_not_collide(spark, raw_root, tmp_path):
    other = str(tmp_path / "copy2")
    write(f"{other}/clickstream/ingest_date=2026-02-12/part-00000.parquet", platform_events([
        ("ev1", 9, 2, "view", "2026-02-11 09:00:00", 4250)]))      # same id as copy 1's ev1
    df, _ = sources.read_events(spark, f"{raw_root},{other}", None, 7)
    ids = sorted(x.event_id for x in df.collect())
    assert "r1-ev1" in ids and ids.count("ev1") == 2       # copy 1's own re-send still duplicates
    ev = curate.curate_events(df, products(spark), Observation("m")).collect()
    assert len([e for e in ev if e.event_id.endswith("ev1")]) == 2
    assert {e.customer_id for e in ev if e.event_id == "r1-ev1"} == {9 + 10**9}


def test_migrations_add_column_and_evolve_partition_in_place(spark, tmp_path):
    from kloudkart.publish import tables
    from kloudkart.config import Settings
    s = Settings(namespace="kk_unit_migrate")
    spark.sql(f"DROP TABLE IF EXISTS {s.t('events')}")
    spark.sql(f"DROP TABLE IF EXISTS {s.t('order_lines')}")
    for stmt in tables.ddl(s)[:3]:
        spark.sql(stmt)
    spark.sql(f"INSERT INTO {s.t('events')} (event_id, event_type, event_ts, source_system, source_file) "
              "VALUES ('e1', 'view', TIMESTAMP '2026-03-01 10:00:00', 'platform', 'f')")
    first = spark.sql(f"SELECT snapshot_id FROM {s.t('events')}.snapshots").collect()
    done = tables.migrate(spark, s)
    assert len(done) == 2 and tables.migrate(spark, s) == []           # idempotent
    assert "correction_reason" in spark.table(s.t("order_lines")).columns
    assert "days(event_ts)" in tables.partition_spec(spark, s.t("events"))
    assert spark.sql(f"SELECT snapshot_id FROM {s.t('events')}.snapshots").collect() == first  # no data rewrite
    spark.sql(f"INSERT INTO {s.t('events')} (event_id, event_type, event_ts, source_system, source_file) "
              "VALUES ('e2', 'view', TIMESTAMP '2026-03-02 10:00:00', 'platform', 'f')")
    specs = {r.spec_id for r in spark.sql(f"SELECT spec_id FROM {s.t('events')}.files").collect()}
    assert len(specs) == 2 and spark.table(s.t("events")).count() == 2   # old + new spec read together


def test_comparison_days_same_weekday_skip_promo_and_dark_days():
    class P:
        def __init__(self, code, s, e):
            self.promo_code, self.starts_at, self.ends_at = code, s, e
    p1 = P("A", dt.datetime(2025, 6, 18, 20), dt.datetime(2025, 6, 18, 22))     # a Wednesday
    p2 = P("B", dt.datetime(2025, 6, 11, 10), dt.datetime(2025, 6, 11, 12))     # promo a week earlier
    active = {dt.date(2025, 5, 1) + dt.timedelta(days=i) for i in range(120)} - {dt.date(2025, 6, 25)}
    days = promo.comparison_days([p1, p2], active)["A"]
    assert all(d.weekday() == 2 for d in days)
    assert dt.date(2025, 6, 11) not in days and dt.date(2025, 6, 25) not in days
    assert days == [dt.date(2025, 5, 28), dt.date(2025, 6, 4), dt.date(2025, 7, 2), dt.date(2025, 7, 9)]


# ------------------------------------------- promotion refresh after a month reprocess
def test_affected_promos_and_day_ranges():
    class P:
        def __init__(self, code, s, e):
            self.promo_code, self.starts_at, self.ends_at = code, s, e
    a = P("A", dt.datetime(2025, 6, 18, 20), dt.datetime(2025, 6, 18, 22))
    b = P("B", dt.datetime(2025, 8, 20, 20), dt.datetime(2025, 8, 20, 22))
    c = P("C", dt.datetime(2025, 7, 30, 20), dt.datetime(2025, 7, 30, 22))      # comparison days reach into August
    comp = {"A": [dt.date(2025, 6, 4), dt.date(2025, 6, 11), dt.date(2025, 6, 25), dt.date(2025, 7, 2)],
            "B": [dt.date(2025, 8, 6), dt.date(2025, 8, 13), dt.date(2025, 8, 27), dt.date(2025, 9, 3)],
            "C": [dt.date(2025, 7, 16), dt.date(2025, 7, 23), dt.date(2025, 8, 6), dt.date(2025, 8, 13)]}
    stored = dict(comp)
    june = promo.affected_promos([a, b, c], comp, stored, dt.date(2025, 6, 1), dt.date(2025, 7, 1))
    assert set(june) == {"A"}
    august = promo.affected_promos([a, b, c], comp, stored, dt.date(2025, 8, 1), dt.date(2025, 9, 1))
    assert set(august) == {"B", "C"}                       # C: its comparison days are in August
    moved = dict(stored, B=[dt.date(2025, 8, 6)])           # B's comparison days changed elsewhere
    assert promo.affected_promos([a, b, c], comp, moved, dt.date(2025, 6, 1), dt.date(2025, 7, 1)) == {
        "A": "a window day is in the reprocessed month", "B": "comparison days changed"}
    assert set(promo.affected_promos([a, b, c], comp, {"A": comp["A"]}, dt.date(2025, 1, 1),
                                     dt.date(2025, 2, 1))) == {"B", "C"}   # no stored row
    assert promo._day_ranges([dt.date(2025, 6, 3), dt.date(2025, 6, 1), dt.date(2025, 6, 2), dt.date(2025, 6, 9)]) == [
        (dt.date(2025, 6, 1), dt.date(2025, 6, 4)), (dt.date(2025, 6, 9), dt.date(2025, 6, 10))]


def _promo_fixture(spark, s):
    from kloudkart.publish import tables
    spark.sql(f"CREATE NAMESPACE IF NOT EXISTS lake.{s.namespace}")
    for r in spark.sql(f"SHOW TABLES IN lake.{s.namespace}").collect():   # the Hadoop catalog has no CASCADE
        spark.sql(f"DROP TABLE lake.{s.namespace}.{r.tableName} PURGE")
    for stmt in tables.ddl(s):
        spark.sql(stmt)
    tables.migrate(spark, s)
    days = [dt.date(2025, 5, 1) + dt.timedelta(days=i) for i in range(153)]          # May to September
    ev = [(f"e{d}", f"s{d}", 1, "Fashion", "view", dt.datetime.combine(d, dt.time(20, 30)), "platform", "f")
          for d in days]
    spark.createDataFrame(ev, "event_id string, session_id string, product_id int, category string, "
                              "event_type string, event_ts timestamp, source_system string, source_file string"
                          ).createOrReplaceTempView("ev_in")
    spark.sql(f"INSERT INTO {s.t('events')} (event_id, session_id, product_id, category, event_type, event_ts, "
              "source_system, source_file) SELECT * FROM ev_in")
    ol = [(f"o{d}", 1, 1, "Fashion", 1, Decimal("100.00"), Decimal("0.00"), Decimal("100.00"), False, False, True,
           dt.datetime.combine(d, dt.time(20, 45)), "f") for d in days]
    spark.createDataFrame(ol, "order_id string, line_no int, product_id int, category string, quantity int, "
                              "gross_ghs decimal(14,2), discount_ghs decimal(12,2), net_revenue_ghs decimal(14,2), "
                              "is_free_gift boolean, is_bulk_buyer boolean, counts_as_sale boolean, "
                              "order_ts timestamp, source_file string").createOrReplaceTempView("ol_in")
    spark.sql(f"INSERT INTO {s.t('order_lines')} (order_id, line_no, product_id, category, quantity, gross_ghs, "
              "discount_ghs, net_revenue_ghs, is_free_gift, is_bulk_buyer, counts_as_sale, order_ts, source_file) "
              "SELECT * FROM ol_in")
    spark.sql(f"INSERT INTO {s.t('products')} (product_id, category, list_price_ghs) VALUES (1, 'Fashion', 50.00)")
    spark.sql(f"INSERT INTO {s.t('promotions')} (promo_code, promo_name, category, discount_pct, starts_at, ends_at) "
              "VALUES ('A', 'a', 'Fashion', 20, TIMESTAMP '2025-06-18 20:00:00', TIMESTAMP '2025-06-18 22:00:00'), "
              "('B', 'b', 'Fashion', 20, TIMESTAMP '2025-08-20 20:00:00', TIMESTAMP '2025-08-20 22:00:00')")
    promo.refresh_daily(spark, s, None)


def _rows(df, like=None):
    """Rows without computed_at; with `like`, cast to that table's column types first (a fresh build has
    decimal lifts that the table stores as double)."""
    if like is not None:
        df = df.select([F.col(f.name).cast(f.dataType) for f in like.schema.fields])
    return sorted((r.asDict() for r in df.drop("computed_at").collect()), key=lambda r: r["promo_code"])


def test_month_refresh_recomputes_only_affected_promos_and_equals_full(spark):
    from kloudkart.config import Settings
    s = Settings(namespace="kk_unit_promo")
    _promo_fixture(spark, s)
    t = s.t("promo_performance")
    assert promo.refresh(spark, s)["mode"] == "full"
    before = {r.promo_code: r for r in spark.table(t).collect()}
    assert before["A"].comparison_days == [dt.date(2025, 6, 4), dt.date(2025, 6, 11), dt.date(2025, 6, 25),
                                           dt.date(2025, 7, 2)]
    # a June reprocess changes one line on one of A's comparison days (one commit, like the month job)
    spark.sql(f"UPDATE {s.t('order_lines')} SET net_revenue_ghs = 500.00 WHERE order_id = 'o2025-06-25'")
    info = promo.refresh(spark, s, "2025-06")
    assert info["mode"] == "partial" and set(info["affected"]) == {"A"}
    after = {r.promo_code: r for r in spark.table(t).collect()}
    assert after["B"].computed_at == before["B"].computed_at               # B was not recomputed
    assert after["A"].base_net_revenue_ghs == Decimal("200.00")             # (100 + 100 + 500 + 100) / 4
    assert _rows(spark.table(t)) == _rows(promo.build(spark, s), spark.table(t))   # identical to a full rebuild


def test_month_refresh_falls_back_to_full_when_inputs_are_not_one_step(spark):
    from kloudkart.config import Settings
    s = Settings(namespace="kk_unit_promo")
    _promo_fixture(spark, s)
    promo.refresh(spark, s)
    spark.sql(f"UPDATE {s.t('products')} SET list_price_ghs = 60.00")          # reference data changed
    assert promo.refresh(spark, s, "2025-06") == {"mode": "full", "reason": "reference data changed"}
    spark.sql(f"UPDATE {s.t('order_lines')} SET net_revenue_ghs = 1.00 WHERE order_id = 'o2025-08-20'")
    spark.sql(f"UPDATE {s.t('order_lines')} SET net_revenue_ghs = 2.00 WHERE order_id = 'o2025-08-21'")
    info = promo.refresh(spark, s, "2025-06")                                 # two commits: not this run's alone
    assert info == {"mode": "full", "reason": "fact tables changed outside this run"}
    t = spark.table(s.t("promo_performance"))
    assert _rows(t) == _rows(promo.build(spark, s), t)


# ------------------------------------------------------- write-audit-publish
WAP_NS = "kk_unit_wap"


def _wap_root(r, price_pesewas=4250, event_type="view"):
    """A complete tiny raw root: reference data, one platform event folder,
    one order export."""
    os.makedirs(f"{r}/reference", exist_ok=True)
    pq.write_table(pa.table({
        "product_id": pa.array([1, 2], pa.int32()), "product_name": ["Phone", "Rice"],
        "category": ["Phones and Accessories", "Groceries"], "subcategory": ["x", "y"], "brand": ["a", "b"],
        "list_price_ghs": pa.array([Decimal("100.00"), Decimal("50.00")], pa.decimal128(12, 2)),
        "launched_on": pa.array([dt.date(2024, 1, 1)] * 2, pa.date32())}), f"{r}/reference/products.parquet")
    with open(f"{r}/reference/promotions.csv", "w") as f:
        f.write("promo_code,promo_name,category,hero_product_id,discount_pct,starts_at_local,ends_at_local\n"
                "FS1,Flash,Groceries,2,10,2026-03-04 20:00,2026-03-04 22:00\n")
    write(f"{r}/clickstream/ingest_date=2026-03-02/part-00000.parquet", platform_events([
        ("w1", 9, 2, event_type, "2026-03-01 08:00:00", price_pesewas),
        ("w2", 9, 2, "view", "2026-03-01 08:05:00", price_pesewas)]))
    write(f"{r}/orders/export_date=2026-03-03/part-00000.parquet", order_table([
        ("KK-1", 1, 5, "0.00", "2026-03-01 10:00:00", "web", "delivered", "2026-03-03 02:15:00")], True))
    return r


def _wap_settings(spark, root):
    from kloudkart.config import Settings
    spark.sql(f"CREATE NAMESPACE IF NOT EXISTS lake.{WAP_NS}")
    for t in spark.sql(f"SHOW TABLES IN lake.{WAP_NS}").collect():
        spark.sql(f"DROP TABLE lake.{WAP_NS}.{t.tableName} PURGE")
    return Settings(data_root=root, namespace=WAP_NS, late_days=7)


def _refs(spark, s, n):
    return {r.name: r.snapshot_id for r in spark.sql(f"SELECT name, snapshot_id FROM {s.t(n)}.refs").collect()}


def test_rebuild_publishes_only_after_the_audit_passes(spark, tmp_path):
    import rebuild
    s = _wap_settings(spark, _wap_root(str(tmp_path / "good")))
    rebuild.rebuild(spark, s, None, skip_summaries=True)
    assert spark.table(s.t("events")).count() == 2 and spark.table(s.t("order_lines")).count() == 1
    assert spark.table(s.t("products")).count() == 2
    for n in rebuild.STAGED:   # published and the audit branch dropped
        assert set(_refs(spark, s, n)) == {"main", "last-good"}
    good = {n: _refs(spark, s, n)["main"] for n in rebuild.STAGED}

    # Same column, same type, but cedis written where pesewas were expected:
    # only the value audit can see it. Nothing reaches main.
    from kloudkart.config import Settings
    bad = Settings(data_root=_wap_root(str(tmp_path / "cedis"), price_pesewas=50), namespace=WAP_NS, late_days=7)
    with pytest.raises(rebuild.AuditFailure, match="shown price / list price is 0.010"):
        rebuild.rebuild(spark, bad, None, skip_summaries=True)
    refs = _refs(spark, s, "events")
    assert refs["main"] == good["events"] and _refs(spark, s, "order_lines")["main"] == good["order_lines"]
    staged = [b for b in refs if b.startswith("audit_")]
    assert len(staged) == 1   # kept for inspection
    assert {r.price_ghs for r in spark.table(f"{s.t('events')}.branch_{staged[0]}").collect()} == {Decimal("0.50")}
    assert {r.price_ghs for r in spark.table(s.t("events")).collect()} == {Decimal("42.50")}


def test_unmapped_event_type_is_explained_and_nothing_published(spark, tmp_path):
    import rebuild
    s = _wap_settings(spark, _wap_root(str(tmp_path / "x"), event_type="add_to_basket"))
    with pytest.raises(curate.PreflightFailure, match="add_to_basket"):
        rebuild.rebuild(spark, s, None, skip_summaries=True)
    assert "main" not in _refs(spark, s, "events")   # the table never had anything published
    assert spark.table(s.t("products")).count() == 0


def test_arrival_window_rule_same_in_python_and_spark(spark):
    cases = [("/d/clickstream/ingest_date=2026-03-08/p.parquet", "2026-02-28 23:00:00"),   # 8 days after: late
             ("/d/clickstream/ingest_date=2026-03-07/p.parquet", "2026-02-01 00:00:00"),   # 7 days: in window
             ("/d/clickstream/ingest_date=2026-01-02/p.parquet", "2025-12-31 10:00:00"),   # across a year
             ("/d/clickstream/year=2025/month=03/p.parquet", "2025-02-10 10:00:00"),       # next month: ok
             ("/d/clickstream/year=2025/month=03/p.parquet", "2025-01-10 10:00:00"),       # two months: late
             ("/d/clickstream/year=2025/month=01/p.parquet", "2024-11-30 10:00:00"),       # across a year: late
             ("/d/clickstream/year=2025/month=03/p.parquet", "2025-03-10 10:00:00")]
    df = spark.createDataFrame([(f, ts(t)) for f, t in cases], "source_file string, event_ts timestamp")
    got = df.select("source_file", F.trunc("event_ts", "MM").alias("m"),
                    curate._too_late(7).alias("late")).collect()
    assert [r.late for r in got] == [curate.arrived_too_late(r.source_file, r.m, 7) for r in got]
    assert [r.late for r in got] == [True, False, False, False, True, True, False]


def test_late_arrival_fails_the_audit_and_nothing_published(spark, tmp_path):
    import rebuild
    r = _wap_root(str(tmp_path / "late"))
    write(f"{r}/clickstream/ingest_date=2026-03-20/part-00000.parquet", platform_events([
        ("w9", 9, 2, "view", "2026-02-27 08:00:00", 4250)]))      # 20 days after February ended
    s = _wap_settings(spark, r)
    with pytest.raises(rebuild.AuditFailure, match="ingest_date=2026-03-20: 1 events arrived later"):
        rebuild.rebuild(spark, s, None, skip_summaries=True)
    assert "main" not in _refs(spark, s, "events")


def test_unknown_product_fails_the_audit(spark, tmp_path):
    import rebuild
    r = _wap_root(str(tmp_path / "p"))
    write(f"{r}/clickstream/ingest_date=2026-03-03/part-00000.parquet", platform_events([
        ("w7", 9, 3, "view", "2026-03-02 08:00:00", 4250)]))      # product 3 is not in the catalogue
    s = _wap_settings(spark, r)
    with pytest.raises(rebuild.AuditFailure, match="1 events for products not in the catalogue"):
        rebuild.rebuild(spark, s, None, skip_summaries=True)

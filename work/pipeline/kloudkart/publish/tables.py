"""DDL for every curated table. Created once with IF NOT EXISTS; after that
the tables are only ever changed by ALTER (schema / partition evolution),
never dropped and re-created, so snapshot history survives every rebuild.

Layout choices are argued in docs/decisions/0002-curated-table-layout.md.
"""
from ..config import Settings

COMMON_PROPS = """
  'format-version'='2',
  'write.parquet.compression-codec'='zstd',
  'write.target-file-size-bytes'='268435456',
  'write.distribution-mode'='hash',
  'write.metadata.delete-after-commit.enabled'='true',
  'write.metadata.previous-versions-max'='50',
  'history.expire.max-snapshot-age-ms'='2592000000',
  'history.expire.min-snapshots-to-keep'='20'"""


def ddl(s: Settings) -> list[str]:
    ns = f"lake.{s.namespace}"
    return [
        f"CREATE NAMESPACE IF NOT EXISTS {ns}",
        f"""CREATE TABLE IF NOT EXISTS {s.t('events')} (
  event_id string NOT NULL COMMENT 'unique per event; duplicates from the Feb-2026 re-send removed',
  session_id string, customer_id bigint COMMENT 'null = anonymous (legacy null and platform 0 unified)',
  product_id int COMMENT 'null for searches', category string COMMENT 'from products, at build time',
  event_type string NOT NULL COMMENT 'view|search|cart_add|wishlist|purchase (both platforms mapped)',
  event_ts timestamp NOT NULL COMMENT 'UTC instant (Accra = UTC+0)',
  price_ghs decimal(12,2) COMMENT 'price shown, cedis (platform pesewas / 100)',
  device string, city string, referrer string, order_id string COMMENT 'purchase events only',
  app_version string COMMENT 'platform app events only', source_system string NOT NULL,
  source_file string NOT NULL COMMENT 'raw export file the row came from (lineage)')
USING iceberg PARTITIONED BY (months(event_ts))
TBLPROPERTIES ({COMMON_PROPS})""",
        f"""CREATE TABLE IF NOT EXISTS {s.t('order_lines')} (
  order_id string NOT NULL, line_no int NOT NULL, customer_id bigint, product_id int, category string,
  quantity int, unit_price_ghs decimal(12,2),
  discount_exported_ghs decimal(12,2) COMMENT 'discount as the order system exported it',
  discount_ghs decimal(12,2) COMMENT 'effective discount: Finance correction if one applies, else exported',
  gross_ghs decimal(14,2) COMMENT 'quantity * unit price',
  net_revenue_ghs decimal(14,2) COMMENT 'gross - effective discount',
  promo_code string, is_free_gift boolean COMMENT 'zero-priced FREEGIFT line: real, kept, no revenue',
  is_bulk_buyer boolean COMMENT 'customer 100001, the reseller account (kept, flagged)',
  status string COMMENT 'latest exported status', counts_as_sale boolean COMMENT 'status not cancelled/returned',
  order_ts timestamp NOT NULL COMMENT 'UTC, gateway one-hour lag removed',
  order_ts_recorded timestamp COMMENT 'as exported', gateway_shift_fixed boolean,
  channel string, city string, export_date date, exported_at timestamp,
  superseded_copies int COMMENT 'older exports of this line that were replaced',
  correction_raised_on date COMMENT 'Finance list date, when a correction was applied',
  source_file string NOT NULL)
USING iceberg PARTITIONED BY (months(order_ts))
TBLPROPERTIES ({COMMON_PROPS})""",
        f"""CREATE TABLE IF NOT EXISTS {s.t('finance_corrections')} (
  order_id string, line_no int, correct_discount_ghs decimal(12,2), reason string, raised_on date,
  outcome string COMMENT 'applied | duplicate_row | no_such_order_line | conflicting_amount | invalid',
  discount_before_ghs decimal(12,2), raw_line_no string, raw_amount string,
  source_file string, loaded_at timestamp, run_id string)
USING iceberg TBLPROPERTIES ({COMMON_PROPS})""",
        f"""CREATE TABLE IF NOT EXISTS {s.t('products')} (
  product_id int, product_name string, category string, subcategory string, brand string,
  list_price_ghs decimal(12,2), launched_on date) USING iceberg TBLPROPERTIES ({COMMON_PROPS})""",
        f"""CREATE TABLE IF NOT EXISTS {s.t('promotions')} (
  promo_code string, promo_name string, category string, hero_product_id int, discount_pct int,
  starts_at timestamp, ends_at timestamp) USING iceberg TBLPROPERTIES ({COMMON_PROPS})""",
        f"""CREATE TABLE IF NOT EXISTS {s.t('pipeline_runs')} (
  run_id string, job string, scope string, status string, started_at timestamp, finished_at timestamp,
  seconds double, detail string COMMENT 'json: snapshot ids, counts, error')
USING iceberg TBLPROPERTIES ({COMMON_PROPS})""",
        f"""CREATE TABLE IF NOT EXISTS {s.t('reconciliation')} (
  run_id string, scope string, source string, month string, stage string, reason string, rows bigint)
USING iceberg TBLPROPERTIES ({COMMON_PROPS})""",
    ]


# --------------------------------------------------------------- migrations
# Changes requested after the tables existed. Applied in place with ALTER, so
# existing data files and snapshots are untouched (no history rewrite), and
# re-applied idempotently on every run so a brand-new lake ends up identical.
#   CR-1 (Finance): every corrected line says why       -> docs/decisions/0006
#   CR-2 (Adwoa): last-90-days by day & category queries -> docs/decisions/0006
NEW_COLUMNS = {
    "order_lines": [("correction_reason", "string",
                     "Finance reason text, set on corrected lines only", "correction_raised_on")],
}
PARTITION_EVOLUTION = {   # table -> (old field, new field); new data only
    "events": ("months(event_ts)", "days(event_ts)"),
}


def partition_spec(spark, table: str) -> list[str]:
    rows = spark.sql(f"DESCRIBE TABLE {table}").collect()
    return [r.data_type for r in rows if (r.col_name or "").startswith("Part ")]


def migrate(spark, s: Settings) -> list[str]:
    done = []
    for name, cols in NEW_COLUMNS.items():
        have = set(spark.table(s.t(name)).columns)
        for col, typ, comment, after in cols:
            if col not in have:
                spark.sql(f"ALTER TABLE {s.t(name)} ADD COLUMN {col} {typ} COMMENT '{comment}' AFTER {after}")
                done.append(f"{name}: added column {col}")
    for name, (old, new) in PARTITION_EVOLUTION.items():
        spec = partition_spec(spark, s.t(name))
        if old in spec and new not in spec:
            spark.sql(f"ALTER TABLE {s.t(name)} REPLACE PARTITION FIELD {old} WITH {new}")
            done.append(f"{name}: partition {old} -> {new} (new writes only)")
    return done


def create_all(spark, s: Settings):
    for stmt in ddl(s):
        spark.sql(stmt)
    for change in migrate(spark, s):
        print("[migrate]", change)

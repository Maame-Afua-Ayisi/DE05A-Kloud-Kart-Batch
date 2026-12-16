"""Explicit schemas for every raw source. No inference, no merging.

Each raw export family has its own contract, because the storefront and the
order system changed format part-way through the history. The contract is
what the export *must* look like; ingest/contracts.py checks every file's footer
against it before Spark reads a row, so a changed column stops the run
instead of being read as nulls or silently cast.
"""
from pyspark.sql.types import (DateType, DecimalType, DoubleType, IntegerType,
                               LongType, StringType, StructField, StructType,
                               TimestampNTZType, TimestampType)

# Clickstream written by the legacy storefront (event dates before 2025-07-14),
# folders year=YYYY/month=MM by month of ARRIVAL.
CLICK_LEGACY = StructType([
    StructField("event_id", StringType()),
    StructField("session_id", StringType()),
    StructField("customer_id", LongType()),          # null = anonymous
    StructField("product_id", IntegerType()),        # null for searches
    StructField("event_type", StringType()),         # page_view/search/cart_add/wishlist/purchase
    StructField("event_ts", TimestampNTZType()),     # naive; Accra wall clock (= UTC)
    StructField("price_ghs", DoubleType()),
    StructField("device", StringType()),
    StructField("city", StringType()),
    StructField("referrer", StringType()),
    StructField("order_id", StringType()),
])

# Clickstream written by the new platform (event dates from 2025-07-14),
# folders ingest_date=YYYY-MM-DD by day of ARRIVAL.
CLICK_PLATFORM = StructType([
    StructField("event_id", StringType()),
    StructField("session_id", StringType()),
    StructField("customer_id", LongType()),          # 0 = anonymous
    StructField("product_id", IntegerType()),
    StructField("event_type", StringType()),         # view/search/add_to_cart/wishlist/purchase
    StructField("event_ts", TimestampType()),        # UTC instant
    StructField("price_pesewas", LongType()),        # integer pesewas, not cedis
    StructField("device", StringType()),
    StructField("city", StringType()),
    StructField("referrer", StringType()),
    StructField("order_id", StringType()),
    StructField("app_version", StringType()),
])

_ORDER_COMMON_HEAD = [
    StructField("order_id", StringType()),
    StructField("line_no", IntegerType()),
]
_ORDER_COMMON_TAIL = [
    StructField("product_id", IntegerType()),
    StructField("quantity", IntegerType()),
    StructField("unit_price_ghs", DecimalType(12, 2)),
    StructField("discount_ghs", DecimalType(12, 2)),
    StructField("promo_code", StringType()),
    StructField("order_ts", TimestampNTZType()),     # naive; Accra wall clock
    StructField("channel", StringType()),
    StructField("city", StringType()),
    StructField("status", StringType()),
    StructField("exported_at", TimestampNTZType()),
]
# Monthly order-line exports from the order system, before / after it moved
# to the platform's customer ids (export_date >= 2025-08-02).
ORDERS_LEGACY = StructType(_ORDER_COMMON_HEAD + [StructField("customer_id", LongType())]
                           + _ORDER_COMMON_TAIL)
ORDERS_PLATFORM = StructType(_ORDER_COMMON_HEAD + [StructField("customer_id", StringType())]
                             + _ORDER_COMMON_TAIL)

PRODUCTS = StructType([
    StructField("product_id", IntegerType()),
    StructField("product_name", StringType()),
    StructField("category", StringType()),
    StructField("subcategory", StringType()),
    StructField("brand", StringType()),
    StructField("list_price_ghs", DecimalType(12, 2)),
    StructField("launched_on", DateType()),
])

# CSVs are read as strings and parsed explicitly, so a malformed value is
# counted and reported rather than silently becoming null.
PROMOTIONS_CSV = StructType([StructField(c, StringType()) for c in (
    "promo_code", "promo_name", "category", "hero_product_id", "discount_pct",
    "starts_at_local", "ends_at_local")])

CORRECTIONS_CSV = StructType([StructField(c, StringType()) for c in (
    "order_id", "line_no", "correct_discount_ghs", "reason", "raised_on")])

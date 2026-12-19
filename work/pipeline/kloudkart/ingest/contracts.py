"""Schema contracts, checked on every raw file's footer before Spark reads it.

Why: with an explicit read schema, Spark reads a *renamed* column as nulls and
can coerce some *re-typed* columns without complaint. Either would put wrong
numbers in front of Nana without an error. So every file is compared with the
contract first, and any difference that could change a number stops the run
with a message naming the file and the column.

Reading a Parquet footer is metadata only (a few KB per file), so this is not
"processing the events in Python": no row is touched here.
"""
from __future__ import annotations

import glob
import os
from concurrent.futures import ThreadPoolExecutor

import pyarrow.parquet as pq

# family -> ordered (column, arrow type) pairs the export must carry
CONTRACTS = {
    "click_legacy": [
        ("event_id", "string"), ("session_id", "string"), ("customer_id", "int64"),
        ("product_id", "int32"), ("event_type", "string"), ("event_ts", "timestamp[us]"),
        ("price_ghs", "double"), ("device", "string"), ("city", "string"),
        ("referrer", "string"), ("order_id", "string")],
    "click_platform": [
        ("event_id", "string"), ("session_id", "string"), ("customer_id", "int64"),
        ("product_id", "int32"), ("event_type", "string"),
        ("event_ts", "timestamp[us, tz=UTC]"), ("price_pesewas", "int64"),
        ("device", "string"), ("city", "string"), ("referrer", "string"),
        ("order_id", "string"), ("app_version", "string")],
    "orders_legacy": [
        ("order_id", "string"), ("line_no", "int32"), ("customer_id", "int64"),
        ("product_id", "int32"), ("quantity", "int32"),
        ("unit_price_ghs", "decimal128(12, 2)"), ("discount_ghs", "decimal128(12, 2)"),
        ("promo_code", "string"), ("order_ts", "timestamp[us]"), ("channel", "string"),
        ("city", "string"), ("status", "string"), ("exported_at", "timestamp[us]")],
    "orders_platform": [
        ("order_id", "string"), ("line_no", "int32"), ("customer_id", "string"),
        ("product_id", "int32"), ("quantity", "int32"),
        ("unit_price_ghs", "decimal128(12, 2)"), ("discount_ghs", "decimal128(12, 2)"),
        ("promo_code", "string"), ("order_ts", "timestamp[us]"), ("channel", "string"),
        ("city", "string"), ("status", "string"), ("exported_at", "timestamp[us]")],
}


class ContractViolation(RuntimeError):
    """A raw export does not match its contract. The run must stop."""


def _footer(path: str):
    s = pq.read_schema(path)
    return path, [(n, str(s.field(n).type)) for n in s.names]


def parquet_files(dirs: list[str]) -> list[str]:
    out = []
    for d in dirs:
        out.extend(sorted(glob.glob(os.path.join(d, "*.parquet"))))
    return out


def check(family: str, files: list[str]) -> dict:
    """Compare every file's footer with the contract. Returns a summary;
    raises ContractViolation listing every offending file and column."""
    want = CONTRACTS[family]
    want_d = dict(want)
    problems, extras = [], {}
    with ThreadPoolExecutor(16) as ex:
        for path, got in ex.map(_footer, files):
            got_d = dict(got)
            for col, typ in want:
                if col not in got_d:
                    problems.append(f"{path}: column '{col}' ({typ}) is missing"
                                    + (f"; new column(s) {sorted(set(got_d) - set(want_d))}"
                                       " present - renamed?" if set(got_d) - set(want_d) else ""))
                elif got_d[col] != typ:
                    problems.append(f"{path}: column '{col}' is {got_d[col]}, contract says {typ}")
            for col in got_d.keys() - want_d.keys():
                extras.setdefault(col, []).append(path)
    if problems:
        head = "\n  ".join(problems[:20])
        more = f"\n  ... and {len(problems) - 20} more" if len(problems) > 20 else ""
        raise ContractViolation(
            f"SCHEMA CONTRACT BROKEN for {family}: {len(problems)} problem(s) in "
            f"{len(files)} file(s). Nothing was written.\n  {head}{more}\n"
            "Fix: confirm the change with the exporting team, then add a new contract "
            "version and a mapping in work/pipeline/kloudkart/ingest/sources.py (see docs/runbooks/recovery.md#schema-change).")
    # Extra columns are not read (the read schema is explicit), so they cannot
    # change a number; they are reported so a human can decide to adopt them.
    return {"family": family, "files": len(files),
            "ignored_extra_columns": {c: len(p) for c, p in extras.items()}}


def footer_rows(files: list[str]) -> int:
    """Row count from Parquet footers: an independent count of what the
    exporter wrote, for the reconciliation (no data pages read)."""
    with ThreadPoolExecutor(16) as ex:
        return sum(ex.map(lambda f: pq.read_metadata(f).num_rows, files))

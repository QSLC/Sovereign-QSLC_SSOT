#!/usr/bin/env python3
"""Stage canonical QSLC revenue CSV imports without touching providers or the SSOT workbook.

The script intentionally does not fetch Stripe/bank data, transfer funds, store credentials,
or write into the master workbook. It normalizes already-exported CSV rows and reports
exceptions for review before the records are promoted to the private SSOT.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

FIELDS = [
    "sale_date", "product_id", "product_name", "customer_reference", "currency",
    "gross_amount", "tax_amount", "discount_amount", "refund_amount",
    "dispute_amount", "processor_fee", "payment_status", "processor",
    "checkout_session_id", "payment_intent_id", "charge_id", "payout_id",
    "payout_date", "bank_deposit_id", "bank_deposit_date",
    "bank_account_last4", "channel", "campaign", "source_reference",
]

AMOUNT_FIELDS = (
    "gross_amount", "tax_amount", "discount_amount", "refund_amount",
    "dispute_amount", "processor_fee",
)


def money(value: str | None) -> Decimal:
    if value is None or value.strip() == "":
        return Decimal("0.00")
    try:
        return Decimal(value.strip()).quantize(Decimal("0.01"))
    except InvalidOperation as exc:
        raise ValueError(f"invalid money value: {value!r}") from exc


def normalize(row: dict[str, str], source_file: str) -> dict[str, str]:
    item = {field: (row.get(field) or "").strip() for field in FIELDS}
    item["source_reference"] = item["source_reference"] or source_file
    currency = item["currency"].upper()
    if len(currency) != 3 or not currency.isalpha():
        raise ValueError("currency must be a three-letter ISO code")
    item["currency"] = currency

    amounts = {field: money(item[field]) for field in AMOUNT_FIELDS}
    if amounts["gross_amount"] < 0:
        raise ValueError("gross_amount cannot be negative")
    item["net_sales_before_fees"] = str(
        amounts["gross_amount"] - amounts["tax_amount"]
        - amounts["discount_amount"] - amounts["refund_amount"]
        - amounts["dispute_amount"]
    )
    item["net_after_processor_fees"] = str(
        amounts["gross_amount"] + amounts["tax_amount"]
        - amounts["discount_amount"] - amounts["refund_amount"]
        - amounts["dispute_amount"] - amounts["processor_fee"]
    )

    status = item["payment_status"].lower()
    payment_id = item["payment_intent_id"] or item["charge_id"]
    if status in {"succeeded", "paid", "complete", "completed"}:
        if not payment_id:
            item["reconciliation_status"] = "REVIEW_REQUIRED_MISSING_PAYMENT_ID"
        elif item["bank_deposit_id"] and item["payout_id"]:
            item["reconciliation_status"] = "DEPOSIT_LINKED_NEEDS_AMOUNT_MATCH"
        elif item["payout_id"]:
            item["reconciliation_status"] = "PAYOUT_PENDING_BANK_MATCH"
        else:
            item["reconciliation_status"] = "COLLECTED_PENDING_PAYOUT"
    else:
        item["reconciliation_status"] = "NOT_CONFIRMED_COLLECTED"

    item["source_classification"] = "IMPORTED_UNVERIFIED"
    item["source_file"] = source_file
    return item


def main() -> int:
    home = Path.home()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=home / "QSLC" / "Revenue-Inbox")
    parser.add_argument("--output-dir", type=Path, default=home / "QSLC" / "Revenue-Output")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    ledger: list[dict[str, str]] = []
    exceptions: list[dict[str, str]] = []
    seen_ids: set[str] = set()
    files = sorted(args.input_dir.glob("*.csv")) if args.input_dir.exists() else []

    for path in files:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            missing = [field for field in FIELDS if field not in (reader.fieldnames or [])]
            if missing:
                exceptions.append({
                    "source_file": path.name,
                    "row_number": "0",
                    "reason": "MISSING_REQUIRED_COLUMNS",
                    "detail": ", ".join(missing),
                })
                continue
            for row_number, row in enumerate(reader, start=2):
                try:
                    item = normalize(row, path.name)
                    payment_key = item["payment_intent_id"] or item["charge_id"]
                    if payment_key and payment_key in seen_ids:
                        item["reconciliation_status"] = "DUPLICATE_REVIEW"
                        exceptions.append({
                            "source_file": path.name,
                            "row_number": str(row_number),
                            "reason": "DUPLICATE_PAYMENT_REFERENCE",
                            "detail": payment_key,
                        })
                    elif payment_key:
                        seen_ids.add(payment_key)
                    item["source_row"] = str(row_number)
                    ledger.append(item)
                except Exception as exc:
                    exceptions.append({
                        "source_file": path.name,
                        "row_number": str(row_number),
                        "reason": "ROW_VALIDATION_ERROR",
                        "detail": str(exc),
                    })

    ledger_fields = FIELDS + [
        "net_sales_before_fees", "net_after_processor_fees",
        "reconciliation_status", "source_classification", "source_file", "source_row",
    ]
    ledger_path = args.output_dir / "revenue-ledger-staged.csv"
    with ledger_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=ledger_fields)
        writer.writeheader()
        writer.writerows(ledger)

    exception_path = args.output_dir / "revenue-import-exceptions.csv"
    with exception_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["source_file", "row_number", "reason", "detail"])
        writer.writeheader()
        writer.writerows(exceptions)

    totals: dict[str, Decimal] = defaultdict(Decimal)
    for row in ledger:
        if row["reconciliation_status"] not in {
            "DUPLICATE_REVIEW", "NOT_CONFIRMED_COLLECTED",
            "REVIEW_REQUIRED_MISSING_PAYMENT_ID",
        }:
            totals[row["currency"]] += Decimal(row["net_after_processor_fees"])

    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "input_directory": str(args.input_dir),
        "files_seen": [path.name for path in files],
        "rows_staged": len(ledger),
        "exception_count": len(exceptions),
        "source_classification": "IMPORTED_UNVERIFIED",
        "eligible_net_after_processor_fees_by_currency": {
            key: str(value) for key, value in sorted(totals.items())
        },
        "outputs": [ledger_path.name, exception_path.name],
        "safety": {
            "provider_api_calls": False,
            "money_moved": False,
            "secrets_read_or_written": False,
            "master_ssot_overwritten": False,
            "human_reconciliation_required": True,
        },
    }
    (args.output_dir / "run-manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print(json.dumps(manifest, indent=2))
    return 0 if not exceptions else 2


if __name__ == "__main__":
    raise SystemExit(main())

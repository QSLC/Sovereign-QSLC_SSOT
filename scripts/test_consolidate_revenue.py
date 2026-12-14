import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("consolidate_revenue.py")
spec = importlib.util.spec_from_file_location("consolidate_revenue", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class RevenueNormalizationTests(unittest.TestCase):
    def test_paid_payment_requires_payout_and_deposit_match(self):
        row = {field: "" for field in module.FIELDS}
        row.update({
            "currency": "usd", "gross_amount": "49.00", "tax_amount": "0.00",
            "payment_status": "succeeded", "payment_intent_id": "pi_demo",
            "processor_fee": "1.72",
        })
        normalized = module.normalize(row, "sample.csv")
        self.assertEqual(normalized["reconciliation_status"], "COLLECTED_PENDING_PAYOUT")
        self.assertEqual(normalized["net_after_processor_fees"], "47.28")
        self.assertEqual(normalized["source_classification"], "IMPORTED_UNVERIFIED")

    def test_bank_reference_still_requires_amount_match(self):
        row = {field: "" for field in module.FIELDS}
        row.update({
            "currency": "USD", "gross_amount": "149.00", "payment_status": "paid",
            "charge_id": "ch_demo", "payout_id": "po_demo",
            "bank_deposit_id": "bank_demo",
        })
        normalized = module.normalize(row, "sample.csv")
        self.assertEqual(normalized["reconciliation_status"], "DEPOSIT_LINKED_NEEDS_AMOUNT_MATCH")

    def test_missing_payment_reference_requires_review(self):
        row = {field: "" for field in module.FIELDS}
        row.update({"currency": "USD", "gross_amount": "49.00", "payment_status": "succeeded"})
        normalized = module.normalize(row, "sample.csv")
        self.assertEqual(normalized["reconciliation_status"], "REVIEW_REQUIRED_MISSING_PAYMENT_ID")


if __name__ == "__main__":
    unittest.main()

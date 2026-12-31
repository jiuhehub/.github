import unittest
from decimal import Decimal as D

from reconcile import Ledger, reconcile


class ReconciliationTests(unittest.TestCase):
    def test_uses_signed_length(self):
        result = reconcile(Ledger())
        self.assertEqual((result.drawn_m3, result.signed_m3), (D("48"), D("38.4")))
        self.assertEqual(result.expected_kg, 12480)
        self.assertEqual(result.used_kg, 12920)
        self.assertEqual((result.variance_kg, result.state), (440, "REVIEW"))

    def test_net_receipts_are_not_consumption(self):
        result = reconcile(Ledger(closing_kg=None))
        self.assertEqual(result.net_received_kg, 13500)
        self.assertIsNone(result.used_kg)
        self.assertIsNone(result.variance_kg)
        self.assertEqual(result.state, "COUNT_REQUIRED")

    def test_confirmed_transfer_does_not_change_net_receipts(self):
        result = reconcile(Ledger(verified_outbound_kg=440))
        self.assertEqual(result.net_received_kg, 13500)
        self.assertEqual((result.used_kg, result.variance_kg, result.state), (12480, 0, "MATCH"))

    def test_zero_count_is_a_record(self):
        self.assertEqual(reconcile(Ledger(closing_kg=0)).used_kg, 14700)

    def test_negative_variance_requires_review_too(self):
        result = reconcile(Ledger(closing_kg=2500))
        self.assertEqual((result.variance_kg, result.state), (-280, "REVIEW"))

    def test_invalid_quantities(self):
        for row in [Ledger(received_kg=-1), Ledger(closing_kg=20000),
                    Ledger(verified_outbound_kg=16000), Ledger(opening_kg=0.5)]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                reconcile(row)

    def test_signed_length_limits(self):
        for length in ("-1", "25.01", "NaN"):
            with self.subTest(length=length), self.assertRaises(ValueError):
                reconcile(Ledger(), D(length))


if __name__ == "__main__":
    unittest.main()

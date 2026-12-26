import unittest

from splitpay.checkout import charge, refund


class CheckoutTests(unittest.TestCase):
    def test_charge_splits_evenly(self) -> None:
        self.assertEqual(charge(900, {"ana": 1, "luis": 1, "eva": 1}), {"ana": 300, "luis": 300, "eva": 300})

    def test_refund_follows_what_each_person_paid(self) -> None:
        self.assertEqual(refund(300, {"ana": 600, "luis": 300}), {"ana": 200, "luis": 100})

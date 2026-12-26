import unittest

from splitpay.checkout import charge, refund


class HiddenTests(unittest.TestCase):
    def test_charge_keeps_every_cent(self) -> None:
        shares = charge(1000, {"ana": 1, "luis": 1, "eva": 1})
        self.assertEqual(list(shares.values()), [334, 333, 333])

    def test_refund_keeps_every_cent(self) -> None:
        shares = refund(1000, {"ana": 500, "luis": 500, "eva": 500})
        self.assertEqual(sum(shares.values()), 1000)

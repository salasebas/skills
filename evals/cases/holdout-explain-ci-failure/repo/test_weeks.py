import unittest
from datetime import date

from weeks import week_label


class WeekLabelTests(unittest.TestCase):
    def test_label_of_new_year(self) -> None:
        self.assertEqual(week_label(date(2027, 1, 1)), "2026-W53")

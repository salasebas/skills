import unittest

from durations import parse_duration


class ParseDurationTests(unittest.TestCase):
    def test_combined_units(self) -> None:
        self.assertEqual(parse_duration("1h30m"), 5400)

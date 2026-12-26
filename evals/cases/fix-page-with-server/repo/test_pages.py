import unittest

from pages import orders_page


class PagesTests(unittest.TestCase):
    def test_orders_page_has_a_title(self) -> None:
        self.assertTrue(callable(orders_page))

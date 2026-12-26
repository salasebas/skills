import os
import unittest
from unittest.mock import patch

from fetcher import retries


class SettingsTests(unittest.TestCase):
    def test_retries_come_from_the_environment(self) -> None:
        with patch.dict(os.environ, {"FETCH_RETRIES": "5"}):
            self.assertEqual(retries(), 5)

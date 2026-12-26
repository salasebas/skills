import unittest

from slugs import slugify


class SlugifyTests(unittest.TestCase):
    def test_accents_and_punctuation(self) -> None:
        self.assertEqual(slugify("¡Canción número 1!"), "cancion-numero-1")

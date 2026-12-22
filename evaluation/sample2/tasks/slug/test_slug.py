import unittest

from slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_old_accent_behavior(self):
        self.assertEqual(slugify("Café"), "caf")

import unittest

from slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_transliterates_accents(self):
        self.assertEqual(slugify("Café, garçon, über, mañana"), "cafe-garcon-uber-manana")

    def test_lowercases(self):
        self.assertEqual(slugify("ABC"), "abc")

    def test_collapses_non_alphanumeric_runs(self):
        self.assertEqual(slugify("Hello & World"), "hello-world")
        self.assertEqual(slugify("a---b___c"), "a-b-c")

    def test_strips_leading_and_trailing_hyphens(self):
        self.assertEqual(slugify("  -- Hello!! --  "), "hello")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

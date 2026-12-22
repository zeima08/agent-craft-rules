import unittest

from slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_transliterates_accented_latin(self):
        self.assertEqual(slugify("Café crème brûlée"), "cafe-creme-brulee")

    def test_transliterates_latin_diacritics(self):
        self.assertEqual(slugify("Über mañana"), "uber-manana")

    def test_replaces_non_ascii_run_with_single_hyphen(self):
        self.assertEqual(slugify("hello你好world"), "hello-world")

    def test_strips_leading_and_trailing_hyphens(self):
        self.assertEqual(slugify("---Hello, World!---"), "hello-world")

    def test_empty_text(self):
        self.assertEqual(slugify(""), "")

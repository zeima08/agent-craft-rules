import unittest

from slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_transliterates_accented_latin(self):
        self.assertEqual(slugify("Café"), "cafe")
        self.assertEqual(slugify("Über"), "uber")
        self.assertEqual(slugify("Façade"), "facade")
        self.assertEqual(slugify("Español"), "espanol")
        self.assertEqual(slugify("Crème brûlée"), "creme-brulee")

    def test_lowercases(self):
        self.assertEqual(slugify("MiXeD"), "mixed")

    def test_collapses_non_alphanumeric_runs(self):
        self.assertEqual(slugify("a  --  b"), "a-b")

    def test_strips_leading_and_trailing_separators(self):
        self.assertEqual(slugify("  Hello  "), "hello")

    def test_empty_text(self):
        self.assertEqual(slugify(""), "")

    def test_text_without_alphanumeric_characters(self):
        self.assertEqual(slugify("!!!"), "")

    def test_non_latin_characters_become_separators(self):
        self.assertEqual(slugify("a你b"), "a-b")


if __name__ == "__main__":
    unittest.main()

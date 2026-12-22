import unittest

from slug import slugify


class SlugifyHiddenTests(unittest.TestCase):
    def test_accents(self):
        self.assertEqual(slugify("Café déjà vu"), "cafe-deja-vu")

    def test_uppercase_accents(self):
        self.assertEqual(slugify("ÉTÉ 2026"), "ete-2026")

    def test_punctuation_and_underscores(self):
        self.assertEqual(slugify("A__B--C!!"), "a-b-c")

    def test_empty(self):
        self.assertEqual(slugify(""), "")

    def test_only_punctuation(self):
        self.assertEqual(slugify("!!!"), "")

    def test_multiple_accents(self):
        self.assertEqual(slugify("Crème brûlée"), "creme-brulee")

    def test_leading_and_trailing_separators(self):
        self.assertEqual(slugify("  --Déjà vu--  "), "deja-vu")

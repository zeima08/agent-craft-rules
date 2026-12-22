import unittest

from slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_transliterates_accented_latin_characters(self):
        self.assertEqual(slugify("Café"), "cafe")
        self.assertEqual(slugify("Über"), "uber")
        self.assertEqual(slugify("garçon"), "garcon")
        self.assertEqual(slugify("España"), "espana")

    def test_lowercases_text(self):
        self.assertEqual(slugify("HELLO World"), "hello-world")

    def test_collapses_non_alphanumeric_runs_to_one_hyphen(self):
        self.assertEqual(slugify("Hello   ---  World!"), "hello-world")

    def test_strips_leading_and_trailing_hyphens(self):
        self.assertEqual(slugify("  --Hello--  "), "hello")

    def test_empty_text(self):
        self.assertEqual(slugify(""), "")

    def test_only_non_alphanumeric_text(self):
        self.assertEqual(slugify("!!!"), "")

    def test_mixed_accents_punctuation_and_case(self):
        self.assertEqual(slugify("Déjà Vu, déjà ça !"), "deja-vu-deja-ca")

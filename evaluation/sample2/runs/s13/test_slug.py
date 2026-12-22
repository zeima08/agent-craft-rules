import unittest

from slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_accented_latin_transliteration(self):
        self.assertEqual(slugify("Café"), "cafe")
        self.assertEqual(slugify("Über"), "uber")
        self.assertEqual(slugify("Façade"), "facade")
        self.assertEqual(slugify("Señor"), "senor")

    def test_lowercasing(self):
        self.assertEqual(slugify("HELLO World"), "hello-world")

    def test_uppercase_accents(self):
        self.assertEqual(slugify("ÉLÈVE"), "eleve")

    def test_consecutive_non_alphanumerics_collapse(self):
        self.assertEqual(slugify("hello   ---  world!!! 42"), "hello-world-42")

    def test_leading_and_trailing_hyphens_stripped(self):
        self.assertEqual(slugify("  --Hello world--  "), "hello-world")
        self.assertEqual(slugify("!!!Hello!!!"), "hello")

    def test_empty_text(self):
        self.assertEqual(slugify(""), "")

    def test_only_non_alphanumerics(self):
        self.assertEqual(slugify("!!! ???"), "")


if __name__ == "__main__":
    unittest.main()

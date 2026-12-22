import unittest

from slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_accents_transliterated(self):
        self.assertEqual(slugify("Café"), "cafe")
        self.assertEqual(slugify("Über"), "uber")
        self.assertEqual(slugify("garçon"), "garcon")
        self.assertEqual(slugify("España"), "espana")

    def test_lowercased(self):
        self.assertEqual(slugify("HELLO WORLD"), "hello-world")

    def test_punctuation_runs_become_single_hyphen(self):
        self.assertEqual(slugify("a --- b"), "a-b")
        self.assertEqual(slugify("foo / bar"), "foo-bar")

    def test_trimmed_hyphens(self):
        self.assertEqual(slugify("  --Hello--  "), "hello")

    def test_empty_input(self):
        self.assertEqual(slugify(""), "")
        self.assertEqual(slugify("   "), "")

    def test_non_ascii_non_accented(self):
        self.assertEqual(slugify("Привет мир"), "")
        self.assertEqual(slugify("a € b"), "a-b")


if __name__ == "__main__":
    unittest.main()

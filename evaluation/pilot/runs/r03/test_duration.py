import unittest

from duration import parse_duration


class ParseDurationTests(unittest.TestCase):
    def test_minutes(self):
        self.assertEqual(parse_duration("90m"), 5400)

    def test_hours_and_minutes(self):
        self.assertEqual(parse_duration("1h30m"), 5400)

    def test_rejects_unknown_unit(self):
        with self.assertRaises(ValueError):
            parse_duration("1x")

    def test_hours_minutes_seconds(self):
        self.assertEqual(parse_duration("2h30m45s"), 9045)

    def test_zero_is_allowed(self):
        self.assertEqual(parse_duration("0s"), 0)

    def test_seconds_only(self):
        self.assertEqual(parse_duration("45s"), 45)

    def test_rejects_out_of_order_units(self):
        for text in ("30m1h", "45s2m", "1h30s2m"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_duration(text)

    def test_rejects_duplicate_units(self):
        for text in ("1h2h", "3m4m"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_duration(text)

    def test_rejects_missing_unit(self):
        for text in ("", "1", "1h30"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_duration(text)

    def test_rejects_signs_and_spaces(self):
        for text in ("+1h", "-1h", "1h 30m", " 1h", "1h "):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_duration(text)

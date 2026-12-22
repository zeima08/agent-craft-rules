import unittest

from duration import parse_duration


class ParseDurationHiddenTests(unittest.TestCase):
    def test_hours_only(self):
        self.assertEqual(parse_duration("2h"), 7200)

    def test_seconds_only(self):
        self.assertEqual(parse_duration("45s"), 45)

    def test_all_units(self):
        self.assertEqual(parse_duration("1h2m3s"), 3723)

    def test_zero(self):
        self.assertEqual(parse_duration("0s"), 0)

    def test_skipped_unit(self):
        self.assertEqual(parse_duration("2h15s"), 7215)

    def test_minutes_above_sixty(self):
        self.assertEqual(parse_duration("1h90m"), 9000)

    def test_invalid_inputs(self):
        for text in ["", "1h 30m", "1h30", "hour", "1h1h", "30m1h", "-1h", "1H", "1.5h", "10"]:
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

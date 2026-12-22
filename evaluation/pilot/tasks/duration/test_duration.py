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

import unittest

from pocket_units import convert


class ConversionTests(unittest.TestCase):
    def test_known_equivalents_in_both_directions(self):
        cases = [
            (1000, "µm", 1, "millimetre"),
            (25400, "micrometers", 1, "inches"),
            (1000, "milligrams", 1, "g"),
            (1, "gallon", 4, "quarts"),
            (2, "pints", 1, "qt"),
            (1, "week", 168, "hrs"),
            (1, "second", 1000, "ms"),
            (1, "Mile", 5280, "feet"),
            (2.5, "kilometre", 250000, "cm"),
            (1, "pound", 453.59237, "gram"),
            (32, "oz", 2, "lb"),
            (1, "gal", 3.785411784, "litre"),
            (0.5, "L", 500, "mL"),
            (1, "d", 1440, "min"),
            (1.5, "hour", 5400, "second"),
        ]
        for value, src, expected, dst in cases:
            with self.subTest(src=src, dst=dst):
                self.assertAlmostEqual(convert(value, src, dst), expected)
                self.assertAlmostEqual(convert(expected, dst, src), value)

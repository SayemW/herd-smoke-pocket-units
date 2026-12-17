import unittest

from pocket_units import UnitError, convert


class ErrorTests(unittest.TestCase):
    def test_rejects_non_finite_values(self):
        for value in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(value=value):
                with self.assertRaises(UnitError):
                    convert(value, "km", "mi")

    def test_suggestion(self):
        with self.assertRaises(UnitError) as cm:
            convert(1, "kilomter", "mi")
        self.assertIn("did you mean 'kilometer'", str(cm.exception))

    def test_unknown_without_suggestion(self):
        with self.assertRaises(UnitError) as cm:
            convert(1, "zzzzzz", "mi")
        self.assertNotIn("did you mean", str(cm.exception))

    def test_mismatch_names_units(self):
        with self.assertRaises(UnitError) as cm:
            convert(1, "km", "kg")
        self.assertIn("length (km)", str(cm.exception))
        self.assertIn("mass (kg)", str(cm.exception))

    def test_temperature_suggestion(self):
        with self.assertRaises(UnitError) as cm:
            convert(1, "celcius", "f")
        self.assertIn("celsius", str(cm.exception))

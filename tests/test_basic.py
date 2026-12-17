import unittest

from pocket_units import convert, UnitError


class BasicTests(unittest.TestCase):
    def test_km_to_mi(self):
        self.assertAlmostEqual(convert(5, "km", "mi"), 3.10686, places=4)

    def test_mismatch(self):
        with self.assertRaises(UnitError):
            convert(1, "km", "kg")


if __name__ == "__main__":
    unittest.main()

import unittest
from contextlib import redirect_stdout
from io import StringIO

from pocket_units import UnitError, convert
from pocket_units.cli import main


class TemperatureTests(unittest.TestCase):
    def test_readme_example(self):
        with redirect_stdout(StringIO()) as output:
            self.assertEqual(main(["100", "F", "C"]), 0)
        self.assertEqual(output.getvalue(), "100 °F = 37.7778 °C\n")

    def test_equivalent_readings(self):
        for readings in ({"C": 0, "F": 32, "K": 273.15},
                         {"celsius": 100, "Fahrenheit": 212, "kelvin": 373.15},
                         {"°C": -40, "°F": -40, "k": 233.15}):
            for src, value in readings.items():
                for dst, expected in readings.items():
                    with self.subTest(value=value, src=src, dst=dst):
                        self.assertAlmostEqual(convert(value, src, dst), expected)

    def test_mismatch(self):
        with self.assertRaises(UnitError):
            convert(1, "K", "km")

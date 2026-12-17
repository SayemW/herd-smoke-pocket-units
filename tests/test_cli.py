import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

from pocket_units.cli import main


class CliTests(unittest.TestCase):
    def test_readme_length_example(self):
        with redirect_stdout(StringIO()) as output:
            self.assertEqual(main(["5", "km", "mi"]), 0)
        self.assertEqual(output.getvalue(), "5 km = 3.10686 mi\n")

    def test_failures_only_write_to_stderr(self):
        cases = [
            ([], 2, "usage:"),
            (["1", "m"], 2, "usage:"),
            (["1", "m", "to", "km"], 2, "usage:"),
            (["abc", "m", "km"], 1, "abc"),
            (["nan", "m", "km"], 1, "value must be a finite number"),
            (["inf", "m", "km"], 1, "value must be a finite number"),
            (["1", "m", "kilomter"], 1, "did you mean 'kilometer'"),
            (["1", "kg", "s"], 1, "cannot convert mass"),
        ]
        for args, status, message in cases:
            with self.subTest(args=args):
                out, err = StringIO(), StringIO()
                with redirect_stdout(out), redirect_stderr(err):
                    self.assertEqual(main(args), status)
                self.assertEqual(out.getvalue(), "")
                self.assertIn(message, err.getvalue())

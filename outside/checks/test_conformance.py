"""Spike 0, conformance. Outside the seal: this check is from the future.

The judge is the Busicom 141-PF calculator program of 1971, which nobody here wrote.
It runs on the pinned core. The expected answers are arithmetic, not our opinion.
The first case is the worked example in the recovered listing's own notes:
the square root of 2 prints as 1.4142135623730 with the square-root sign.
"""
import unittest

from harness.calculator import Calculator


class BusicomConformance(unittest.TestCase):
    def last_line(self, keys):
        with Calculator() as calculator:
            paper = calculator.press(keys)
        self.assertTrue(paper, "the calculator printed nothing")
        return paper[-1]

    def test_square_root_of_two(self):
        line = self.last_line(["2", "SQRT"])
        self.assertEqual(line.digits, "1.4142135623730")
        self.assertEqual(line.sign, "SQRT")

    def test_multiplication(self):
        line = self.last_line(["8", "5", "*", "7", "2", "="])
        self.assertEqual(line.digits.strip(), "6120")

    def test_addition(self):
        line = self.last_line(["1", "2", "3", "+", "4", "5", "6", "+", "="])
        self.assertEqual(line.digits.strip(), "579")


if __name__ == "__main__":
    unittest.main()

import math
import unittest
from simulation import *


class ModelTests(unittest.TestCase):
    def test_value(self):
        self.assertAlmostEqual(vacancy_fraction(10),math.exp(-10))
    def test_monotonic_and_domain(self):
        self.assertLess(vacancy_fraction(20),vacancy_fraction(5))
        with self.assertRaises(ValueError):
            vacancy_fraction(1)


if __name__ == "__main__":
    unittest.main()

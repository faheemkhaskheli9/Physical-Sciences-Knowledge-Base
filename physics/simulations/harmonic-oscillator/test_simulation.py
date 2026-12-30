import math
import unittest
from simulation import sample


class ModelTests(unittest.TestCase):
    def test_energy_and_period(self):
        for i in range(100):
            self.assertAlmostEqual(sample(1, 4, 0.5, i/20)[2], 0.5)
        self.assertAlmostEqual(sample(1, 4, 0.5, math.pi)[0], 0.5)

    def test_invalid(self):
        for args in [(0, 1, 1, 0), (1, -1, 1, 0), (1, 1, 1, -1), (1, 1, float("nan"), 0)]:
            with self.assertRaises(ValueError):
                sample(*args)

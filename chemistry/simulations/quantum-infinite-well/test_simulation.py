import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_energy_and_boundaries(self):
        self.assertAlmostEqual(state(2, 0)[0], 4*state(1, 0)[0])
        self.assertAlmostEqual(state(1, 0)[1], 0)
        self.assertAlmostEqual(state(2, 1)[1], 0)
    def test_normalization(self):
        self.assertAlmostEqual(sum(state(3, (i+.5)/200)[1]**2 for i in range(200))/200, 1)


if __name__ == "__main__":
    unittest.main()

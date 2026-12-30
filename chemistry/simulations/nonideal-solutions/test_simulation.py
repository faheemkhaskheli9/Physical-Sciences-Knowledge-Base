import math
import unittest
from simulation import partial_pressures


class ModelTests(unittest.TestCase):
    def test_ideal_pure_and_symmetric(self):
        self.assertEqual(partial_pressures(.5, 20, 10, 0), (10, 5))
        self.assertEqual(partial_pressures(0, 20, 10, .8), (0, 10))
        self.assertAlmostEqual(sum(partial_pressures(.5, 20, 10, .8)), 15*math.exp(.2))

    def test_invalid(self):
        for args in [(-1, 1, 1, 0), (.5, 0, 1, 0), (.5, 1, 1, 2)]:
            with self.assertRaises(ValueError):
                partial_pressures(*args)

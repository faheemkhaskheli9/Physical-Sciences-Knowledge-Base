import math
import unittest
from simulation import summarize, simulate


class UncertaintyTests(unittest.TestCase):
    def test_known_sample(self):
        mean, sd, u = summarize([9.9, 10, 10.1])
        self.assertAlmostEqual(mean, 10)
        self.assertAlmostEqual(sd, .1)
        self.assertAlmostEqual(u, .1 / math.sqrt(3))

    def test_seed_and_degenerate(self):
        self.assertEqual(simulate(30), simulate(30))
        self.assertEqual(simulate(4, mean=7, sd=0), (7, 0, 0))
        with self.assertRaises(ValueError):
            summarize([1])
        with self.assertRaises(ValueError):
            simulate(4, sd=-1)
        with self.assertRaises(ValueError):
            summarize([1, float("nan")])

import unittest
from simulation import estimate


class ModelTests(unittest.TestCase):
    def test_normalization_and_monotonicity(self):
        self.assertEqual(estimate(1),(1,1e10))
        self.assertGreater(estimate(2)[0],estimate(1)[0])
        self.assertLess(estimate(2)[1],estimate(1)[1])
        self.assertAlmostEqual(estimate(2)[0]*estimate(2)[1]/1e10,2)

    def test_range(self):
        with self.assertRaises(ValueError):
            estimate(10)

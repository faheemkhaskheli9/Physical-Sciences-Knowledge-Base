import math
import unittest
from simulation import vapor_pressure


class PhaseTests(unittest.TestCase):
    def test_reference_and_monotonicity(self):
        self.assertAlmostEqual(vapor_pressure(20000, 300, 300, 30000), 20000)
        p = [vapor_pressure(20000, 300, t, 30000) for t in (290, 300, 310)]
        self.assertTrue(p[0] < p[1] < p[2])
        self.assertAlmostEqual(math.log(p[2] / p[1]), 30000/8.31446261815324 * (1/300-1/310))

    def test_invalid_and_overflow(self):
        for args in [(0, 300, 310, 30000), (1, 0, 300, 1), (1, 300, 310, float("nan")), (1, 1, 2, 1e300)]:
            with self.assertRaises(ValueError):
                vapor_pressure(*args)

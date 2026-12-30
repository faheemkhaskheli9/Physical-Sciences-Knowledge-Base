import unittest
from simulation import pressure


class ModelTests(unittest.TestCase):
    def test_boyle_charles(self):
        p = pressure(1, 300, .025)
        self.assertAlmostEqual(p, 99773.5514178389)
        self.assertAlmostEqual(pressure(1, 300, .05), p/2)
        self.assertAlmostEqual(pressure(1, 600, .025), p*2)

    def test_invalid(self):
        for args in [(-1, 300, 1), (1, 0, 1), (1, 300, 0), (1, float("nan"), 1)]:
            with self.assertRaises(ValueError):
                pressure(*args)

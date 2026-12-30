import unittest
from simulation import equilibrium


class EquilibriumTests(unittest.TestCase):
    def test_conservation_and_ratio(self):
        for k in (1e-8, .5, 1, 3, 1e8):
            a, b = equilibrium(.8, 0, k)
            self.assertAlmostEqual(a+b, .8)
            self.assertAlmostEqual(b/a/k, 1)
            self.assertEqual((a, b), equilibrium(0, .8, k))

    def test_zero_and_invalid(self):
        self.assertEqual(equilibrium(0, 0, 1), (0, 0))
        for args in [(-1, 0, 1), (1, 0, 0), (1, 0, float("inf")), (1e308, 1e308, 1)]:
            with self.assertRaises(ValueError):
                equilibrium(*args)

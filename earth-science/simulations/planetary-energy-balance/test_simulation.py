import unittest
from simulation import equilibrium,SIGMA


class ModelTests(unittest.TestCase):
    def test_balance_and_monotonicity(self):
        f,t=equilibrium(1361,.3)
        self.assertAlmostEqual(f,SIGMA*t**4)
        self.assertTrue(254<t<256)
        self.assertLess(equilibrium(1361,.5)[1],t)
        self.assertEqual(equilibrium(1361,1),(0,0))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            equilibrium(1361,-.1)

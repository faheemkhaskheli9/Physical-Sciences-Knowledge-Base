import unittest
from simulation import equilibrium


class ModelTests(unittest.TestCase):
    def test_balances(self):
        for c in (1e-8,.001,.01):
            h,a,b,d,oh=equilibrium(c,1e-4,1e-7)
            self.assertAlmostEqual(a+b+d,c)
            self.assertAlmostEqual(h,b+2*d+oh)
            self.assertAlmostEqual(h*b/a/1e-4,1)
            self.assertAlmostEqual(h*d/b/1e-7,1)

    def test_neutral_invalid(self):
        self.assertAlmostEqual(equilibrium(0,1e-4,1e-7)[0],1e-7)
        with self.assertRaises(ValueError):
            equilibrium(.01,1e-7,1e-4)

import unittest
from simulation import equilibrium


class ModelTests(unittest.TestCase):
    def test_mass_charge_and_mass_action(self):
        for c in (1e-10,1e-6,.01):
            h,a,ha,oh=equilibrium(c,1e-5)
            self.assertAlmostEqual(a+ha,c)
            self.assertAlmostEqual(h,a+oh)
            self.assertAlmostEqual(h*a/ha/1e-5,1)

    def test_neutral_and_invalid(self):
        self.assertAlmostEqual(equilibrium(0,1e-5)[0],1e-7)
        with self.assertRaises(ValueError):
            equilibrium(-1,1e-5)

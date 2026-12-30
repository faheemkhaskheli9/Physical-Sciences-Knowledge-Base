import math
import unittest
from simulation import profile


class ModelTests(unittest.TestCase):
    def test_scale_height(self):
        p,rho,h=profile(101325,288,9.81,287,0)
        self.assertEqual(p,101325)
        self.assertAlmostEqual(rho,p/(287*288))
        self.assertAlmostEqual(profile(101325,288,9.81,287,h)[0],p/math.e)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            profile(101325,0,9.81,287,0)

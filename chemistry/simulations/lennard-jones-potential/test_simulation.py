import math
import unittest
from simulation import pair


class ModelTests(unittest.TestCase):
    def test_minimum(self):
        u,f=pair(2**(1/6))
        self.assertAlmostEqual(u,-1)
        self.assertAlmostEqual(f,0)
        self.assertEqual(pair(1)[0],0)
    def test_force_derivative(self):
        x=.95
        derivative=(pair(x+1e-6)[0]-pair(x-1e-6)[0])/2e-6
        self.assertAlmostEqual(pair(x)[1],-derivative,places=5)
        with self.assertRaises(ValueError):
            pair(0)


if __name__ == "__main__":
    unittest.main()

import math
import unittest
from simulation import *


class ModelTests(unittest.TestCase):
    def test_response_time(self):
        self.assertAlmostEqual(response(4,2,1,4)[0],2*(1-math.exp(-1)))
        self.assertEqual(response(0,2,1,4),(0,2))
    def test_equilibrium_and_sign(self):
        self.assertAlmostEqual(response(100,2,1,4)[0],2)
        self.assertLess(response(1,-2,1,4)[0],0)


if __name__ == "__main__":
    unittest.main()

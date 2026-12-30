import math
import unittest
from simulation import solve


class ModelTests(unittest.TestCase):
    def test_balance_and_bounds(self):
        h,a,res=solve(((.1,.01),(.2,.03)),1e-6)
        self.assertAlmostEqual(res,0,places=12)
        self.assertTrue(0 < a[0] < .1 and 0 < a[1] < .2)
        self.assertGreater(h,.001)
    def test_empty_and_permutation(self):
        self.assertAlmostEqual(solve([],1e-6)[0],.001)
        self.assertAlmostEqual(solve(((.1,.01),(.2,.03)),1e-6)[0],solve(((.2,.03),(.1,.01)),1e-6)[0])
        with self.assertRaises(ValueError):
            solve(((.1,0),),1e-6)


if __name__ == "__main__":
    unittest.main()

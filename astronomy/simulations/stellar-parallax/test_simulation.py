import math
import unittest
from simulation import *


class ModelTests(unittest.TestCase):
    def test_distance(self):
        self.assertAlmostEqual(distance(.1,.005)[0],10)
        self.assertAlmostEqual(distance(.1,.005)[1],.5)
    def test_invalid(self):
        for p,s in [(0,0),(.1,.02),(.1,-1)]:
            with self.assertRaises(ValueError):
                distance(p,s)


if __name__ == "__main__":
    unittest.main()

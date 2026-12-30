import math
import unittest
from simulation import *


class ModelTests(unittest.TestCase):
    def test_known_budget(self):
        self.assertAlmostEqual(budget([("a",.3,1),("b",rectangular(.4*math.sqrt(3)),1)])[0],.5)
    def test_sensitivity_and_invalid(self):
        self.assertEqual(budget([("a",2,-3)])[0],6)
        with self.assertRaises(ValueError):
            budget([("a",-1,1)])


if __name__ == "__main__":
    unittest.main()

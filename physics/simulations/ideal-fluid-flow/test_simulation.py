import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_conservation(self):
        for area in (1,2,4):
            v,p = section(area,2,1,10)
            self.assertAlmostEqual(area*v,2)
            self.assertAlmostEqual(p+v*v/2,10)
    def test_invalid_area(self):
        with self.assertRaises(ValueError):
            section(0,2,1,10)


if __name__ == "__main__":
    unittest.main()

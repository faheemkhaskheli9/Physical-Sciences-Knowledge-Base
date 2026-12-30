import math
import unittest
from simulation import position


class ModelTests(unittest.TestCase):
    def test_apsides_and_kepler_equation(self):
        self.assertAlmostEqual(position(1,.5,0)[0],.5)
        self.assertAlmostEqual(position(1,.5,math.pi)[0],-1.5)
        for e in (0,.5,.99):
            for m in (.01,1,3,5):
                x,y,a=position(1,e,m)
                self.assertAlmostEqual(a-e*math.sin(a),m)
                self.assertAlmostEqual((x+e)**2+y*y/(1-e*e),1)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            position(1,1,0)

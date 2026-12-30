import math
import unittest
from simulation import cell


class ModelTests(unittest.TestCase):
    def test_known_fractions(self):
        for kind,n,expected in [("SC",1,math.pi/6),("BCC",2,math.sqrt(3)*math.pi/8),("FCC",4,math.pi/(3*math.sqrt(2)))]:
            count,side,p=cell(kind,1)
            self.assertEqual(count,n)
            self.assertAlmostEqual(p,expected)
            self.assertAlmostEqual(cell(kind,2)[1],2*side)
            self.assertEqual(cell(kind,2)[2],p)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            cell("unknown",1)
        with self.assertRaises(ValueError):
            cell("FCC",0)

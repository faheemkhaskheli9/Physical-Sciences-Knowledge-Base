import math
import unittest
from simulation import sample


class ModelTests(unittest.TestCase):
    def test_speed_and_curvature(self):
        for i in range(100):
            x,y,vx,vy=sample(1,1,2,i/10)
            self.assertAlmostEqual(math.hypot(vx,vy),2)
        self.assertAlmostEqual(sample(1,1,1,math.tau)[0],0)
        self.assertAlmostEqual(sample(-1,1,1,1)[1],-sample(1,1,1,1)[1])

    def test_zero_and_invalid(self):
        self.assertEqual(sample(0,1,2,3),(6,0,2,0))
        with self.assertRaises(ValueError):
            sample(1,1,1,-1)

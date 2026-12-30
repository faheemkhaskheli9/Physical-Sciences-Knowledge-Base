import math
import unittest
from simulation import frames


class ModelTests(unittest.TestCase):
    def test_fixed_ends_and_mode(self):
        for t,u in frames(cells=80,steps=100):
            self.assertEqual((u[0],u[-1]),(0,0))
            self.assertLess(abs(u[40]-math.cos(math.pi*t)),.002)

    def test_cfl_validation(self):
        with self.assertRaises(ValueError):
            list(frames(cells=100,dt=.1))
        with self.assertRaises(ValueError):
            list(frames(cells=1))

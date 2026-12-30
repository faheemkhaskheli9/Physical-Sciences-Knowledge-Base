import unittest
from simulation import expansion


class ModelTests(unittest.TestCase):
    def test_scaling(self):
        dl,v=expansion(2,1e-5,50)
        self.assertAlmostEqual(dl,.001)
        self.assertAlmostEqual(v,.0015)
        self.assertAlmostEqual(expansion(2,1e-5,-50)[0],-dl)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            expansion(1,1,1)

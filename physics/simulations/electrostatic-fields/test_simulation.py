import unittest
from simulation import field,K


class ModelTests(unittest.TestCase):
    def test_symmetry_and_superposition(self):
        ex,ey,v=field([(1,-1,0),(1,1,0)],0,0)
        self.assertEqual((ex,ey),(0,0))
        self.assertAlmostEqual(v,2*K)
        ex,ey,v=field([(1,-1,0),(-1,1,0)],0,0)
        self.assertAlmostEqual(ex,2*K)
        self.assertEqual((ey,v),(0,0))

    def test_singularity(self):
        with self.assertRaises(ValueError):
            field([(1,0,0)],0,0)

import unittest
from simulation import signed_volume


class ModelTests(unittest.TestCase):
    def test_reflection_translation_and_swap(self):
        p = [(1,0,0),(0,1,0),(0,0,1),(0,0,0)]
        v = signed_volume(p)
        self.assertAlmostEqual(v, 1/6)
        self.assertAlmostEqual(signed_volume([(-x,y,z) for x,y,z in p]), -v)
        self.assertAlmostEqual(signed_volume([(x+2,y-3,z+1) for x,y,z in p]), v)
        self.assertAlmostEqual(signed_volume([p[1],p[0],p[2],p[3]]), -v)

    def test_degenerate_and_invalid(self):
        self.assertEqual(signed_volume([(0,0,0),(1,0,0),(0,1,0),(1,1,0)]), 0)
        with self.assertRaises(ValueError):
            signed_volume([(0,0,0)])

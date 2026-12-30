import unittest
from simulation import collide


class ModelTests(unittest.TestCase):
    def test_conservation_and_elastic_energy(self):
        for e in (0,.5,1):
            a,b=collide(1,2,3,0,e)
            self.assertAlmostEqual(a+2*b,3)
            self.assertLessEqual(.5*a*a+b*b,4.5+1e-12)
        a,b=collide(1,2,3,0,1)
        self.assertAlmostEqual(.5*a*a+b*b,4.5)

    def test_equal_mass_and_invalid(self):
        self.assertEqual(collide(1,1,2,0,1),(0,2))
        with self.assertRaises(ValueError):
            collide(1,1,0,2,1)

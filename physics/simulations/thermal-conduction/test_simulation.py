import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_rate_and_profile(self):
        self.assertEqual(slab(2,1,.5,300,290,.25), (40,295))
    def test_sign_and_zero(self):
        self.assertEqual(slab(2,1,.5,290,300,0)[0], -40)
        self.assertEqual(slab(2,1,.5,300,300,0)[0], 0)


if __name__ == "__main__":
    unittest.main()

import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_triangle(self):
        self.assertEqual(descriptors(3, [(0, 1), (1, 2), (2, 0)]), (3, 3, 1, 1, 2))
    def test_disconnection_and_invalid_edge(self):
        self.assertEqual(descriptors(3, [(0, 1)])[2:4], (2, 0))
        with self.assertRaises(ValueError):
            descriptors(2, [(0, 1), (1, 0)])


if __name__ == "__main__":
    unittest.main()

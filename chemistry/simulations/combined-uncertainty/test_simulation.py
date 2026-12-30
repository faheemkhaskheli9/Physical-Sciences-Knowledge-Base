import unittest
from simulation import combined


class ModelTests(unittest.TestCase):
    def test_correlations(self):
        self.assertAlmostEqual(combined(1,1,3,4),5)
        self.assertEqual(combined(1,1,3,4,1),7)
        self.assertEqual(combined(1,1,3,4,-1),1)
        self.assertEqual(combined(1,-1,3,3,1),0)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            combined(1,1,3,4,1.1)

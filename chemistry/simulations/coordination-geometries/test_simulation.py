import unittest
from collections import Counter
from simulation import arrangements


class ModelTests(unittest.TestCase):
    def test_classes(self):
        rows = list(arrangements())
        self.assertEqual(len(rows), 15)
        self.assertEqual(Counter(row[2] for row in rows), {"cis":12,"trans":3})

    def test_pair_uniqueness(self):
        rows = list(arrangements())
        self.assertEqual(len({row[:2] for row in rows}), 15)
        self.assertIn((0,1,"trans"), rows)
        self.assertIn((0,2,"cis"), rows)

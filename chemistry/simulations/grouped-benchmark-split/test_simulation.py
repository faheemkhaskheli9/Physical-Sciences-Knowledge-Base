import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_group_isolation(self):
        groups = ["a", "a", "b", "c", "c"]
        labels = split(groups, 1)
        self.assertEqual(labels, split(groups, 1))
        self.assertEqual(len(labels), len(groups))
        self.assertEqual(len({g for g,p in zip(groups,labels) if p == "test"}), 1)
        self.assertFalse({g for g,p in zip(groups,labels) if p == "test"} & {g for g,p in zip(groups,labels) if p == "train"})
    def test_invalid_split(self):
        with self.assertRaises(ValueError):
            split(["a"], 1)


if __name__ == "__main__":
    unittest.main()

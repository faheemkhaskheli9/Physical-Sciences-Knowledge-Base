import unittest
from simulation import motifs


class ModelTests(unittest.TestCase):
    def test_counts_and_order(self):
        atoms=["O","C","O","H"]
        self.assertEqual(motifs(atoms,[(0,1,2),(1,2,1),(2,3,1)]),{"carbonyl":1,"carbon_double":0,"hydroxyl_bond":1})
        self.assertEqual(motifs(["C","C"],[(1,0,2)])["carbon_double"],1)

    def test_invalid(self):
        for bonds in [[(0,0,1)],[(0,3,1)],[(0,1,1),(1,0,1)]]:
            with self.assertRaises(ValueError):
                motifs(["C","O"],bonds)

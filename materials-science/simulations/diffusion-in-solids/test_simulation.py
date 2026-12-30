import unittest
from simulation import frames


class ModelTests(unittest.TestCase):
    def test_mass_positivity_and_smoothing(self):
        rows=list(frames([0,0,1,0,0],1,1,.2,20))
        for _,u in rows:
            self.assertAlmostEqual(sum(u),1)
            self.assertGreaterEqual(min(u),0)
        self.assertLess(max(rows[-1][1]),1)

    def test_uniform_and_stability(self):
        self.assertEqual(list(frames([2]*5,1,1,.25,10))[-1][1],(2,)*5)
        with self.assertRaises(ValueError):
            list(frames([1,0,0],1,1,.6,2))

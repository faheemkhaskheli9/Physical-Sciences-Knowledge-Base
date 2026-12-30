import unittest
from simulation import state


class ModelTests(unittest.TestCase):
    def test_invariants(self):
        p,t,w=state(1e5,.01,300,.02,1.4)
        self.assertAlmostEqual(p*.02**1.4,1e5*.01**1.4)
        self.assertAlmostEqual(p*.02/t,1e5*.01/300)
        self.assertGreater(w,0)
        self.assertLess(t,300)
        self.assertEqual(state(1e5,.01,300,.01,1.4),(1e5,300,0))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            state(1e5,.01,300,0,1.4)

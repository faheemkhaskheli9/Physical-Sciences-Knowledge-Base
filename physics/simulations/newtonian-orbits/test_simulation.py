import math
import unittest
from simulation import orbit


class OrbitTests(unittest.TestCase):
    def test_circular_energy_and_return(self):
        rows = list(orbit(1, 1, 2*math.pi/1000, 1000))
        self.assertEqual(len(rows), 1001)
        self.assertLess(max(abs(row[5] + .5) for row in rows), 1e-6)
        self.assertLess(math.hypot(rows[-1][1]-1, rows[-1][2]), 1e-3)

    def test_invalid(self):
        for args in [(0, 1, .01, 10), (1, 1, 1, 10), (1, 1, .01, -1)]:
            with self.assertRaises(ValueError):
                list(orbit(*args))

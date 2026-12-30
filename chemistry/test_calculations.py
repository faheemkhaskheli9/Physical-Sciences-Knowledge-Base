import math
import unittest

from calculations import (moles, molarity, gibbs_energy, first_order_remaining,
                          ph_from_activity, half_life)


class CalculationTests(unittest.TestCase):
    def test_amount_and_concentration(self):
        self.assertAlmostEqual(moles(10, 20), 0.5)
        self.assertAlmostEqual(molarity(0.2, 0.5), 0.4)
        self.assertEqual(moles(0, 20), 0)

    def test_thermodynamics(self):
        self.assertAlmostEqual(gibbs_energy(-10, -0.020, 298), -4.04)

    def test_kinetics(self):
        self.assertAlmostEqual(half_life(0.1), math.log(2) / 0.1)
        self.assertAlmostEqual(first_order_remaining(10, 0.1, half_life(0.1)), 5)
        self.assertEqual(first_order_remaining(10, 0, 2), 10)

    def test_ph(self):
        self.assertAlmostEqual(ph_from_activity(1e-5), 5)

    def test_invalid_inputs(self):
        for fn, args in [(moles, (1, 0)), (molarity, (1, -1)),
                         (gibbs_energy, (1, 1, 0)), (first_order_remaining, (1, 1, -1)),
                         (ph_from_activity, (0,)), (half_life, (0,)),
                         (moles, (float("nan"), 1)), (molarity, (1, float("inf")))]:
            with self.subTest(fn=fn.__name__, args=args), self.assertRaises(ValueError):
                fn(*args)

import unittest

import numpy as np

from src.bootstrap import bootstrap_rounds


class BootstrapTests(unittest.TestCase):
    def test_difference_is_treatment_minus_control(self):
        result, draws = bootstrap_rounds([2, 2, 2], [5, 5], n_boot=50)
        self.assertEqual((result["n_30"], result["n_40"]), (3, 2))
        self.assertEqual(result["diff"], 3)
        self.assertEqual((result["ci_low"], result["ci_high"]), (3, 3))
        np.testing.assert_array_equal(draws, np.full(50, 3))

    def test_same_seed_reproduces_draws(self):
        a, b = [0, 1, 7], [2, 8, 13, 1]
        first, x = bootstrap_rounds(a, b, seed=42, n_boot=100)
        second, y = bootstrap_rounds(a, b, seed=42, n_boot=100)
        self.assertEqual(first, second)
        np.testing.assert_array_equal(x, y)

    def test_swapping_groups_reverses_observed_difference(self):
        a, b = [1, 3, 2], [0, 4, 9, 27]
        forward, _ = bootstrap_rounds(a, b, n_boot=50)
        backward, _ = bootstrap_rounds(b, a, n_boot=50)
        self.assertAlmostEqual(forward["diff"], -backward["diff"])

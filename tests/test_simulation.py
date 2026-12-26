import unittest
from lmath.simulation import logistic_map, logistic_lyapunov_exponent, life_step, life_simulate


class LogisticTests(unittest.TestCase):
    def test_fixed_point_at_r_two(self):
        values = logistic_map(0.5, 2.0, 8)
        self.assertEqual(values[0], 0.5)
        self.assertAlmostEqual(values[-1], 0.5)

    def test_discard_transient(self):
        self.assertEqual(logistic_map(0.5, 2.0, 3, discard=4), [0.5, 0.5, 0.5])

    def test_values_remain_in_unit_interval(self):
        values = logistic_map(0.31, 3.7, 100)
        self.assertTrue(all(0.0 <= x <= 1.0 for x in values))

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):
            logistic_map(1.2, 3.0, 10)
        with self.assertRaises(ValueError):
            logistic_map(0.5, 4.1, 10)

    def test_lyapunov_fixed_point(self):
        self.assertLess(logistic_lyapunov_exponent(0.5, 2.0, 100, 10), 0.0)


class LifeTests(unittest.TestCase):
    def test_blinker_period_two(self):
        grid = [
            [0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0],
        ]
        horizontal = life_step(grid)
        self.assertEqual(sum(map(sum, horizontal)), 3)
        self.assertEqual(life_step(horizontal), grid)

    def test_block_is_stable(self):
        block = [[1, 1], [1, 1]]
        self.assertEqual(life_step(block), block)

    def test_simulation_includes_initial_state(self):
        states = life_simulate([[1, 1], [1, 1]], 3)
        self.assertEqual(len(states), 4)

    def test_invalid_grid(self):
        with self.assertRaises(ValueError):
            life_step([[1, 0], [1]])
        with self.assertRaises(ValueError):
            life_step([[1, 2], [0, 1]])


if __name__ == "__main__":
    unittest.main()

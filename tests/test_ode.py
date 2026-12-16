import math
import unittest
from mathlab.ode import final_value, solve_ivp

class TestODE(unittest.TestCase):
    def test_rk4_exponential_decay(self):
        result = final_value(lambda t, y: -y, 0, 1, 1, 10, "rk4")
        self.assertAlmostEqual(result, math.exp(-1), places=6)

    def test_rk4_more_accurate_than_euler(self):
        exact = math.exp(1)
        euler = final_value(lambda t, y: y, 0, 1, 1, 10, "euler")
        rk4 = final_value(lambda t, y: y, 0, 1, 1, 10, "rk4")
        self.assertLess(abs(rk4-exact), abs(euler-exact))

    def test_grid_and_initial_value(self):
        ts, ys = solve_ivp(lambda t, y: 2*t, 0, 3, 1, 4, "rk4")
        self.assertEqual(len(ts), 5)
        self.assertEqual(ys[0], 3)
        self.assertAlmostEqual(ys[-1], 4)

    def test_heun(self):
        value = final_value(lambda t, y: 1, 0, 0, 2, 4, "heun")
        self.assertAlmostEqual(value, 2)

    def test_backward_integration(self):
        value = final_value(lambda t, y: 1, 2, 2, 0, 4, "rk4")
        self.assertAlmostEqual(value, 0)

    def test_invalid_steps(self):
        with self.assertRaises(ValueError):
            solve_ivp(lambda t, y: y, 0, 1, 1, 0)

    def test_invalid_method(self):
        with self.assertRaises(ValueError):
            solve_ivp(lambda t, y: y, 0, 1, 1, 10, "bad")

if __name__ == "__main__":
    unittest.main()

import unittest
from lmath.optimization import (quadratic_value, quadratic_gradient,
    numerical_gradient, gradient_descent)

class OptimizationTests(unittest.TestCase):
    def setUp(self):
        self.Q = [[2.0, 0.0], [0.0, 4.0]]
        self.b = [-2.0, -8.0]
        self.f = lambda x: quadratic_value(self.Q, self.b, x, 10.0)
        self.g = lambda x: quadratic_gradient(self.Q, self.b, x)

    def test_value_and_gradient(self):
        self.assertAlmostEqual(self.f([1, 2]), 1.0)
        self.assertEqual(self.g([1, 2]), [0.0, 0.0])

    def test_numerical_gradient(self):
        got = numerical_gradient(self.f, [3, -1])
        expected = self.g([3, -1])
        for a, b in zip(got, expected):
            self.assertAlmostEqual(a, b, places=6)

    def test_gradient_descent_converges(self):
        result = gradient_descent(self.f, self.g, [8, -3], learning_rate=1.0)
        self.assertTrue(result["converged"])
        self.assertAlmostEqual(result["x"][0], 1.0, places=6)
        self.assertAlmostEqual(result["x"][1], 2.0, places=6)
        self.assertAlmostEqual(result["value"], 1.0, places=10)

    def test_box_constraints(self):
        result = gradient_descent(self.f, self.g, [8, -3], bounds=([0, 0], [0.5, 1.0]))
        self.assertAlmostEqual(result["x"][0], 0.5, places=6)
        self.assertAlmostEqual(result["x"][1], 1.0, places=6)

    def test_invalid_dimensions(self):
        with self.assertRaises(ValueError):
            quadratic_value([[1, 0]], [1, 2], [0, 0])

if __name__ == "__main__":
    unittest.main()

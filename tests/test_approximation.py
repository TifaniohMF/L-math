import unittest
from mathlab.approximation import (lagrange_evaluate, newton_coefficients,
    newton_evaluate, polynomial_least_squares, polynomial_evaluate)
from mathlab.errors import DimensionError, SingularMatrixError

class ApproximationTests(unittest.TestCase):
    def setUp(self):
        self.x = [0, 1, 2]
        self.y = [1, 3, 9]  # p(x) = 1 + x + x^2

    def test_lagrange_interpolates_nodes(self):
        for x, y in zip(self.x, self.y):
            self.assertAlmostEqual(lagrange_evaluate(self.x, self.y, x), y)

    def test_lagrange_between_nodes(self):
        self.assertAlmostEqual(lagrange_evaluate(self.x, self.y, 1.5), 5.5)

    def test_newton_coefficients(self):
        c = newton_coefficients(self.x, self.y)
        self.assertEqual(c[0], 1.0)
        self.assertAlmostEqual(c[1], 2.0)
        self.assertAlmostEqual(c[2], 2.0)

    def test_newton_evaluation(self):
        self.assertAlmostEqual(newton_evaluate(self.x, self.y, 1.5), 5.5)

    def test_least_squares_exact_quadratic(self):
        c, r = polynomial_least_squares([-2, -1, 0, 1, 2], [5, 1, 1, 5, 13], 2)
        self.assertAlmostEqual(c[0], 1.0, places=9)
        self.assertAlmostEqual(c[1], 2.0, places=9)
        self.assertAlmostEqual(c[2], 2.0, places=9)
        self.assertLess(r, 1e-9)

    def test_least_squares_noisy_data(self):
        c, r = polynomial_least_squares([0, 1, 2, 3], [1, 2, 2, 4], 1)
        self.assertAlmostEqual(polynomial_evaluate(c, 1.5), 2.25, places=8)
        self.assertGreater(r, 0)

    def test_duplicate_abscissas(self):
        with self.assertRaises(ValueError): lagrange_evaluate([1, 1], [2, 3], 0)

    def test_insufficient_points(self):
        with self.assertRaises(DimensionError): polynomial_least_squares([0, 1], [1, 2], 2)

    def test_rank_deficient(self):
        with self.assertRaises(SingularMatrixError): polynomial_least_squares([1, 1, 1], [1, 2, 3], 1)

if __name__ == '__main__':
    unittest.main()

import unittest
from mathlab.numerical import differentiate, integrate, polynomial_value


class TestNumericalCalculus(unittest.TestCase):
    def test_polynomial_value(self):
        self.assertAlmostEqual(polynomial_value([1, -2, 0, 1], 2), 5.0)

    def test_first_derivative_central(self):
        # p(x)=x^3-2x+1 ; p'(2)=10
        self.assertAlmostEqual(differentiate([1, -2, 0, 1], 2, h=1e-4), 10.00000001, places=5)

    def test_first_derivative_forward_and_backward(self):
        self.assertAlmostEqual(differentiate([0, 0, 1], 3, h=1e-5, method="forward"), 6.00001, places=4)
        self.assertAlmostEqual(differentiate([0, 0, 1], 3, h=1e-5, method="backward"), 5.99999, places=4)

    def test_second_derivative(self):
        self.assertAlmostEqual(differentiate([0, 0, 1], 3, h=1e-3, order=2), 2.0, places=5)

    def test_integrals_exact_for_low_degree(self):
        # Integral of x^2 from 0 to 1 = 1/3. Simpson is exact for degree <= 3.
        self.assertAlmostEqual(integrate([0, 0, 1], 0, 1, n=10), 1.0 / 3.0, places=12)
        self.assertAlmostEqual(integrate([0, 0, 1], 0, 1, n=100, method="trapezoid"), 0.33335, places=5)

    def test_midpoint_and_bounds(self):
        self.assertAlmostEqual(integrate([0, 1], 0, 2, n=8, method="midpoint"), 2.0, places=12)
        self.assertAlmostEqual(integrate([0, 1], 2, 0, n=8, method="simpson"), -2.0, places=12)

    def test_validation(self):
        with self.assertRaises(ValueError): differentiate([1, 2], 0, h=0)
        with self.assertRaises(ValueError): integrate([1], 0, 1, n=3, method="simpson")
        with self.assertRaises(ValueError): integrate([1], 0, 1, n=0)
        with self.assertRaises(ValueError): differentiate([1], 0, order=3)


if __name__ == "__main__":
    unittest.main()

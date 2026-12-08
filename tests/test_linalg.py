import unittest

from mathlab.errors import DimensionError, SingularMatrixError
from mathlab.linalg import (
    add_matrices,
    matvec,
    matrix_multiply,
    residual_norm,
    solve,
)


class TestLinearAlgebra(unittest.TestCase):
    def test_matrix_addition(self):
        self.assertEqual(add_matrices([[1, 2]], [[3, 4]]), [[4.0, 6.0]])

    def test_matrix_multiplication(self):
        self.assertEqual(
            matrix_multiply([[1, 2], [3, 4]], [[2], [1]]),
            [[4.0], [10.0]],
        )

    def test_matvec(self):
        self.assertEqual(matvec([[2, 1], [1, 3]], [1, 2]), [4.0, 7.0])

    def test_solve_two_by_two(self):
        A = [[2, 1], [1, 3]]
        b = [5, 7]
        x = solve(A, b)
        self.assertAlmostEqual(x[0], 1.6)
        self.assertAlmostEqual(x[1], 1.8)
        self.assertLess(residual_norm(A, x, b), 1e-10)

    def test_pivoting_required(self):
        A = [[0, 2], [1, 1]]
        b = [4, 3]
        x = solve(A, b)
        self.assertAlmostEqual(x[0], 1.0)
        self.assertAlmostEqual(x[1], 2.0)

    def test_singular_matrix(self):
        with self.assertRaises(SingularMatrixError):
            solve([[1, 2], [2, 4]], [3, 6])

    def test_dimension_error(self):
        with self.assertRaises(DimensionError):
            solve([[1, 2, 3], [4, 5, 6]], [1, 2])

    def test_input_is_not_modified(self):
        A = [[2, 1], [1, 3]]
        b = [5, 7]
        original_A = [row[:] for row in A]
        original_b = b[:]
        solve(A, b)
        self.assertEqual(A, original_A)
        self.assertEqual(b, original_b)


if __name__ == "__main__":
    unittest.main()

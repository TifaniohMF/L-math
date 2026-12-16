"""MathLab: laboratoire de calcul mathématique."""
__version__ = "0.5.0"
from .linalg import add_matrices, determinant, lu_factor, lu_solve, matvec, matrix_multiply, residual_norm, solve
from .spectral import eigen_residual, inverse_power_iteration, power_iteration, rayleigh_quotient
from .approximation import lagrange_evaluate, newton_coefficients, newton_evaluate, polynomial_evaluate, polynomial_least_squares
from .numerical import differentiate, integrate, polynomial_value

__all__ = ["add_matrices", "determinant", "lu_factor", "lu_solve", "matvec", "matrix_multiply", "residual_norm", "solve", "eigen_residual", "inverse_power_iteration", "power_iteration", "rayleigh_quotient", "lagrange_evaluate", "newton_coefficients", "newton_evaluate", "polynomial_evaluate", "polynomial_least_squares", "differentiate", "integrate", "polynomial_value"]

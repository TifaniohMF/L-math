"""L-math : laboratoire léger de mathématiques numériques."""
__version__ = "1.0.0"
from .linalg import add_matrices, determinant, lu_factor, lu_solve, matvec, matrix_multiply, residual_norm, solve
from .spectral import eigen_residual, inverse_power_iteration, power_iteration, rayleigh_quotient
from .approximation import lagrange_evaluate, newton_coefficients, newton_evaluate, polynomial_evaluate, polynomial_least_squares
from .numerical import differentiate, integrate, polynomial_value
from .ode import solve_ivp, final_value
from .statistics import mean, variance, standard_deviation, median, describe, normal_pdf, normal_cdf, binomial_pmf, poisson_pmf, confidence_interval_mean, monte_carlo_integral

__all__ = ["add_matrices", "determinant", "lu_factor", "lu_solve", "matvec", "matrix_multiply", "residual_norm", "solve", "eigen_residual", "inverse_power_iteration", "power_iteration", "rayleigh_quotient", "lagrange_evaluate", "newton_coefficients", "newton_evaluate", "polynomial_evaluate", "polynomial_least_squares", "differentiate", "integrate", "polynomial_value", "solve_ivp", "final_value", "mean", "variance", "standard_deviation", "median", "describe", "normal_pdf", "normal_cdf", "binomial_pmf", "poisson_pmf", "confidence_interval_mean", "monte_carlo_integral", "quadratic_value", "quadratic_gradient", "numerical_gradient", "gradient_descent", "logistic_map", "logistic_lyapunov_exponent", "life_step", "life_simulate"]

from .optimization import quadratic_value, quadratic_gradient, numerical_gradient, gradient_descent

from .simulation import logistic_map, logistic_lyapunov_exponent, life_step, life_simulate

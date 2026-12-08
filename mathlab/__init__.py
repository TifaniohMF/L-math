"""MathLab: laboratoire de calcul mathématique."""
__version__ = "0.1.0"

from .linalg import (
    add_matrices,
    matvec,
    matrix_multiply,
    residual_norm,
    solve,
)

__all__ = [
    "add_matrices",
    "matvec",
    "matrix_multiply",
    "residual_norm",
    "solve",
]

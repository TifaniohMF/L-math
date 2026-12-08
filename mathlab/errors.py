"""Exceptions propres à MathLab."""


class MathLabError(Exception):
    """Classe de base des erreurs MathLab."""


class DimensionError(MathLabError, ValueError):
    """Dimensions incompatibles."""


class SingularMatrixError(MathLabError, ArithmeticError):
    """La matrice est singulière ou numériquement non pivotable."""

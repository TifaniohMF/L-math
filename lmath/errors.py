"""Exceptions propres à L-math."""


class LMathError(Exception):
    """Classe de base des erreurs L-math."""


class DimensionError(LMathError, ValueError):
    """Dimensions incompatibles."""


class SingularMatrixError(LMathError, ArithmeticError):
    """La matrice est singulière ou numériquement non pivotable."""

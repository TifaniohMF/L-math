"""Algèbre linéaire élémentaire sans dépendance externe.

Les matrices sont représentées par des listes de listes de nombres.
Cette représentation favorise la lisibilité pédagogique, pas les performances.
"""
from .errors import DimensionError, SingularMatrixError


def _validate_matrix(A, name="A"):
    if not isinstance(A, (list, tuple)) or len(A) == 0:
        raise DimensionError("{} doit être une matrice non vide".format(name))
    if not isinstance(A[0], (list, tuple)) or len(A[0]) == 0:
        raise DimensionError("{} doit contenir au moins une colonne".format(name))
    cols = len(A[0])
    for row in A:
        if not isinstance(row, (list, tuple)) or len(row) != cols:
            raise DimensionError("{} doit être rectangulaire".format(name))
        for value in row:
            if not isinstance(value, (int, float)):
                raise TypeError("Les coefficients doivent être numériques")
    return len(A), cols


def add_matrices(A, B):
    """Retourne A+B."""
    rows_a, cols_a = _validate_matrix(A, "A")
    rows_b, cols_b = _validate_matrix(B, "B")
    if (rows_a, cols_a) != (rows_b, cols_b):
        raise DimensionError("A et B doivent avoir les mêmes dimensions")
    return [
        [float(A[i][j]) + float(B[i][j]) for j in range(cols_a)]
        for i in range(rows_a)
    ]


def matrix_multiply(A, B):
    """Retourne le produit matriciel AB."""
    rows_a, cols_a = _validate_matrix(A, "A")
    rows_b, cols_b = _validate_matrix(B, "B")
    if cols_a != rows_b:
        raise DimensionError("Le nombre de colonnes de A doit égaler les lignes de B")
    return [
        [
            sum(float(A[i][k]) * float(B[k][j]) for k in range(cols_a))
            for j in range(cols_b)
        ]
        for i in range(rows_a)
    ]


def matvec(A, x):
    """Calcule le produit matrice-vecteur Ax."""
    rows, cols = _validate_matrix(A)
    if len(x) != cols:
        raise DimensionError("La longueur du vecteur doit égaler le nombre de colonnes")
    return [
        sum(float(A[i][j]) * float(x[j]) for j in range(cols))
        for i in range(rows)
    ]


def vector_norm2(x):
    """Norme euclidienne ||x||_2."""
    return sum(float(value) ** 2 for value in x) ** 0.5


def residual_norm(A, x, b):
    """Calcule ||Ax-b||_2."""
    Ax = matvec(A, x)
    if len(Ax) != len(b):
        raise DimensionError("A et b ont des dimensions incompatibles")
    return vector_norm2([Ax[i] - float(b[i]) for i in range(len(b))])


def solve(A, b, tol=1e-12):
    """Résout Ax=b par élimination de Gauss avec pivot partiel.

    Args:
        A: matrice carrée.
        b: second membre.
        tol: seuil absolu de pivot (à interpréter selon l'échelle du problème).

    Returns:
        Liste représentant la solution.

    Raises:
        DimensionError: si les dimensions ne conviennent pas.
        SingularMatrixError: si un pivot est inférieur ou égal au seuil.
    """
    n, m = _validate_matrix(A)
    if n != m:
        raise DimensionError("La matrice A doit être carrée")
    if len(b) != n:
        raise DimensionError("Le vecteur b doit avoir {} composantes".format(n))
    if tol < 0:
        raise ValueError("tol doit être positif ou nul")

    # Copie de travail : les données fournies par l'appelant restent intactes.
    M = [[float(value) for value in row] for row in A]
    rhs = [float(value) for value in b]

    for k in range(n):
        pivot_row = max(range(k, n), key=lambda i: abs(M[i][k]))
        pivot_value = abs(M[pivot_row][k])
        if pivot_value <= tol:
            raise SingularMatrixError(
                "Pivot trop petit à l'étape {} : {}".format(k, pivot_value)
            )

        if pivot_row != k:
            M[k], M[pivot_row] = M[pivot_row], M[k]
            rhs[k], rhs[pivot_row] = rhs[pivot_row], rhs[k]

        for i in range(k + 1, n):
            factor = M[i][k] / M[k][k]
            M[i][k] = 0.0
            for j in range(k + 1, n):
                M[i][j] -= factor * M[k][j]
            rhs[i] -= factor * rhs[k]

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        remainder = rhs[i] - sum(M[i][j] * x[j] for j in range(i + 1, n))
        if abs(M[i][i]) <= tol:
            raise SingularMatrixError("Pivot nul pendant la substitution arrière")
        x[i] = remainder / M[i][i]
    return x

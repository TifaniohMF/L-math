"""Interpolation polynomiale et approximation par moindres carrés.

Les coefficients polynomiaux sont stockés par puissances croissantes :
p(x) = c[0] + c[1] x + ... + c[n] x**n.
"""
from .errors import DimensionError, SingularMatrixError


def _validate_points(xs, ys, distinct=True):
    if not isinstance(xs, (list, tuple)) or not isinstance(ys, (list, tuple)):
        raise TypeError("xs et ys doivent être des listes ou tuples")
    if len(xs) != len(ys) or len(xs) == 0:
        raise DimensionError("xs et ys doivent avoir la même longueur non nulle")
    if any(not isinstance(v, (int, float)) for v in list(xs) + list(ys)):
        raise TypeError("Les points doivent être numériques")
    x = [float(v) for v in xs]
    y = [float(v) for v in ys]
    if distinct and len(set(x)) != len(x):
        raise ValueError("Les abscisses doivent être distinctes")
    return x, y


def lagrange_evaluate(xs, ys, value):
    """Évalue directement le polynôme interpolateur de Lagrange."""
    x, y = _validate_points(xs, ys)
    z = float(value)
    total = 0.0
    for i in range(len(x)):
        basis = 1.0
        for j in range(len(x)):
            if i != j:
                basis *= (z - x[j]) / (x[i] - x[j])
        total += y[i] * basis
    return total


def newton_coefficients(xs, ys):
    """Retourne les différences divisées de Newton, ordre croissant."""
    x, y = _validate_points(xs, ys)
    coeff = y[:]
    n = len(x)
    for order in range(1, n):
        for i in range(n - 1, order - 1, -1):
            denominator = x[i] - x[i - order]
            coeff[i] = (coeff[i] - coeff[i - 1]) / denominator
    return coeff


def newton_evaluate(xs, ys, value):
    """Évalue le polynôme de Newton par schéma emboîté."""
    x, _ = _validate_points(xs, ys)
    coeff = newton_coefficients(x, ys)
    result = coeff[-1]
    for i in range(len(x) - 2, -1, -1):
        result = coeff[i] + (float(value) - x[i]) * result
    return result


def polynomial_least_squares(xs, ys, degree, tol=1e-12):
    """Ajuste un polynôme par QR (Gram-Schmidt modifié).

    Renvoie les coefficients en puissances croissantes et la norme 2 du
    vecteur des résidus. Exige au moins degree+1 points et un rang complet.
    """
    x, y = _validate_points(xs, ys, distinct=False)
    if not isinstance(degree, int) or degree < 0:
        raise ValueError("degree doit être un entier positif ou nul")
    if len(x) < degree + 1:
        raise DimensionError("Il faut au moins degree+1 points")
    if tol <= 0:
        raise ValueError("tol doit être strictement positif")

    m, n = len(x), degree + 1
    columns = [[x[i] ** j for i in range(m)] for j in range(n)]
    qcols, R = [], [[0.0] * n for _ in range(n)]
    for j in range(n):
        v = columns[j][:]
        for i in range(j):
            R[i][j] = sum(qcols[i][k] * v[k] for k in range(m))
            for k in range(m):
                v[k] -= R[i][j] * qcols[i][k]
        # Une seconde passe réduit la perte d'orthogonalité.
        for i in range(j):
            correction = sum(qcols[i][k] * v[k] for k in range(m))
            R[i][j] += correction
            for k in range(m):
                v[k] -= correction * qcols[i][k]
        norm = sum(t * t for t in v) ** 0.5
        if norm <= tol:
            raise SingularMatrixError("Matrice de conception de rang insuffisant")
        R[j][j] = norm
        qcols.append([t / norm for t in v])

    qty = [sum(qcols[j][i] * y[i] for i in range(m)) for j in range(n)]
    coeff = [0.0] * n
    for i in range(n - 1, -1, -1):
        coeff[i] = (qty[i] - sum(R[i][j] * coeff[j] for j in range(i + 1, n))) / R[i][i]

    residual = [sum(coeff[j] * (x[i] ** j) for j in range(n)) - y[i] for i in range(m)]
    residual_norm = sum(t * t for t in residual) ** 0.5
    return coeff, residual_norm


def polynomial_evaluate(coefficients, value):
    """Évalue des coefficients en puissances croissantes (Horner)."""
    if not coefficients:
        raise ValueError("La liste de coefficients ne doit pas être vide")
    z = float(value)
    result = float(coefficients[-1])
    for c in reversed(coefficients[:-1]):
        result = float(c) + z * result
    return result

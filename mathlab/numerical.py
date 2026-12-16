"""Dérivation numérique et quadrature composite pour MathLab.

Les coefficients d'un polynôme sont ordonnés par puissances croissantes.
"""
from .errors import DimensionError


def _validate_coefficients(coefficients):
    if not isinstance(coefficients, (list, tuple)) or not coefficients:
        raise ValueError("coefficients doit être une liste non vide")
    if any(not isinstance(c, (int, float)) for c in coefficients):
        raise TypeError("Les coefficients doivent être numériques")
    return [float(c) for c in coefficients]


def polynomial_value(coefficients, x):
    """Évalue p(x)=c0+c1*x+... par le schéma de Horner."""
    coeff = _validate_coefficients(coefficients)
    z = float(x)
    result = coeff[-1]
    for c in reversed(coeff[:-1]):
        result = c + z * result
    return result


def differentiate(coefficients, x, h=1e-5, method="central", order=1):
    """Approxime la dérivée première ou seconde d'un polynôme.

    Pour order=1 : forward, backward ou central.
    Pour order=2 : central uniquement.
    """
    coeff = _validate_coefficients(coefficients)
    x, h = float(x), float(h)
    if h <= 0:
        raise ValueError("h doit être strictement positif")
    f = lambda z: polynomial_value(coeff, z)
    if order == 1:
        if method == "forward":
            return (f(x + h) - f(x)) / h
        if method == "backward":
            return (f(x) - f(x - h)) / h
        if method == "central":
            return (f(x + h) - f(x - h)) / (2.0 * h)
        raise ValueError("Méthode inconnue : choisir forward, backward ou central")
    if order == 2:
        if method != "central":
            raise ValueError("La dérivée seconde est disponible en méthode central")
        return (f(x + h) - 2.0 * f(x) + f(x - h)) / (h * h)
    raise ValueError("order doit valoir 1 ou 2")


def integrate(coefficients, a, b, n=100, method="simpson"):
    """Intégration composite d'un polynôme sur [a,b]."""
    coeff = _validate_coefficients(coefficients)
    a, b = float(a), float(b)
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n doit être un entier strictement positif")
    if method == "simpson" and n % 2:
        raise ValueError("La méthode de Simpson exige un nombre pair de sous-intervalles")
    h = (b - a) / n
    f = lambda z: polynomial_value(coeff, z)
    if method == "left":
        return h * sum(f(a + i * h) for i in range(n))
    if method == "right":
        return h * sum(f(a + i * h) for i in range(1, n + 1))
    if method == "midpoint":
        return h * sum(f(a + (i + 0.5) * h) for i in range(n))
    if method == "trapezoid":
        return h * (0.5 * f(a) + sum(f(a + i * h) for i in range(1, n)) + 0.5 * f(b))
    if method == "simpson":
        weighted = f(a) + f(b)
        weighted += 4.0 * sum(f(a + i * h) for i in range(1, n, 2))
        weighted += 2.0 * sum(f(a + i * h) for i in range(2, n, 2))
        return h * weighted / 3.0
    raise ValueError("Méthode inconnue : left, right, midpoint, trapezoid ou simpson")

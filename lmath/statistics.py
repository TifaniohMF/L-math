"""Outils de probabilités et statistiques descriptives, sans dépendance externe."""
from math import erf, exp, factorial, pi, sqrt
from random import Random
from statistics import NormalDist


def _data(values):
    xs = [float(x) for x in values]
    if not xs:
        raise ValueError("L'échantillon ne doit pas être vide")
    if any(not (-float('inf') < x < float('inf')) for x in xs):
        raise ValueError("Les données doivent être finies")
    return xs


def mean(values):
    xs = _data(values)
    return sum(xs) / len(xs)


def variance(values, sample=True):
    xs = _data(values)
    if sample and len(xs) < 2:
        raise ValueError("Il faut au moins deux observations pour la variance corrigée")
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1 if sample else len(xs))


def standard_deviation(values, sample=True):
    return sqrt(variance(values, sample=sample))


def median(values):
    xs = sorted(_data(values))
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2.0


def describe(values):
    xs = _data(values)
    return {
        "count": len(xs), "mean": mean(xs), "median": median(xs),
        "min": min(xs), "max": max(xs),
        "variance_sample": variance(xs) if len(xs) > 1 else None,
        "std_sample": standard_deviation(xs) if len(xs) > 1 else None,
    }


def normal_pdf(x, mu=0.0, sigma=1.0):
    if sigma <= 0:
        raise ValueError("sigma doit être strictement positif")
    z = (float(x) - mu) / sigma
    return exp(-0.5 * z * z) / (sigma * sqrt(2.0 * pi))


def normal_cdf(x, mu=0.0, sigma=1.0):
    if sigma <= 0:
        raise ValueError("sigma doit être strictement positif")
    return 0.5 * (1.0 + erf((float(x) - mu) / (sigma * sqrt(2.0))))


def binomial_pmf(k, n, p):
    if not isinstance(n, int) or not isinstance(k, int) or n < 0 or k < 0 or k > n:
        raise ValueError("Il faut des entiers avec 0 <= k <= n")
    if not 0.0 <= p <= 1.0:
        raise ValueError("p doit appartenir à [0, 1]")
    return factorial(n) / (factorial(k) * factorial(n-k)) * p**k * (1-p)**(n-k)


def poisson_pmf(k, rate):
    if not isinstance(k, int) or k < 0 or rate < 0:
        raise ValueError("k doit être un entier positif et rate >= 0")
    return exp(-rate) * rate**k / factorial(k) if rate else (1.0 if k == 0 else 0.0)


def confidence_interval_mean(values, confidence=0.95, population_sigma=None):
    """IC bilatéral normal de la moyenne; sigma populationnel optionnel.

    Si population_sigma est absent, utilise l'écart-type empirique et la loi
    normale standard (approximation valable surtout pour les grands n).
    """
    xs = _data(values)
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence doit appartenir à ]0, 1[")
    if len(xs) < 2:
        raise ValueError("Au moins deux observations sont nécessaires")
    sigma = standard_deviation(xs) if population_sigma is None else float(population_sigma)
    if sigma < 0:
        raise ValueError("population_sigma doit être positif")
    z = NormalDist().inv_cdf((1.0 + confidence) / 2.0)
    margin = z * sigma / sqrt(len(xs))
    m = mean(xs)
    return m - margin, m + margin


def monte_carlo_integral(function, a, b, samples=10000, seed=None):
    """Estime l'intégrale de f sur [a,b] par échantillonnage uniforme."""
    if not isinstance(samples, int) or samples <= 0:
        raise ValueError("samples doit être un entier strictement positif")
    if a == b:
        return 0.0, 0.0
    rng = Random(seed)
    width = b - a
    ys = [float(function(rng.uniform(a, b))) for _ in range(samples)]
    estimate = width * sum(ys) / samples
    if samples < 2:
        return estimate, float("nan")
    sample_mean = sum(ys) / samples
    s2 = sum((y - sample_mean) ** 2 for y in ys) / (samples - 1)
    standard_error = abs(width) * sqrt(s2 / samples)
    return estimate, standard_error

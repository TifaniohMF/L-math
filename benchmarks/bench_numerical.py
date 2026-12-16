"""Benchmark indicatif des méthodes de quadrature composite."""
import time
from mathlab.numerical import integrate

COEFF = [0.0, 0.0, 0.0, 1.0]  # f(x)=x^3 ; intégrale sur [0,1] = 1/4
METHODS = ("left", "right", "midpoint", "trapezoid", "simpson")
N = 20000

for method in METHODS:
    start = time.perf_counter()
    value = integrate(COEFF, 0.0, 1.0, n=N, method=method)
    elapsed = time.perf_counter() - start
    print("{:<10} valeur={:.12g} erreur={:.3e} temps={:.6f}s".format(
        method, value, abs(value - 0.25), elapsed))

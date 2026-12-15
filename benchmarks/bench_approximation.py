"""Micro-benchmark interpolation et moindres carrés (temps indicatifs)."""
import time
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mathlab.approximation import lagrange_evaluate, newton_coefficients, newton_evaluate, polynomial_least_squares


def timed(label, function):
    start = time.perf_counter()
    result = function()
    elapsed = time.perf_counter() - start
    print("{:<30} {:.6f} s".format(label, elapsed))
    return result


def main():
    xs = [i / 10.0 for i in range(21)]
    ys = [1.0 + 2.0 * x - 0.5 * x * x + 0.02 * ((i % 3) - 1) for i, x in enumerate(xs)]
    target = 0.73
    print("MathLab — benchmark approximation (temps dépendants du matériel)")
    timed("Lagrange, une évaluation", lambda: lagrange_evaluate(xs, ys, target))
    coeff = timed("Newton, construction", lambda: newton_coefficients(xs, ys))
    timed("Newton, une évaluation", lambda: newton_evaluate(xs, ys, target))
    timed("Moindres carrés, degré 2", lambda: polynomial_least_squares(xs, ys, 2))
    print("Nombre de coefficients Newton:", len(coeff))


if __name__ == "__main__":
    main()

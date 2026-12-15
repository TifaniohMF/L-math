"""Benchmark pédagogique des méthodes spectrales (temps indicatifs)."""
import time
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mathlab.spectral import power_iteration, inverse_power_iteration

A = [[2.0, 0.0, 0.0], [0.0, 5.0, 0.0], [0.0, 0.0, 9.0]]
for name, method in (("puissance", power_iteration), ("puissance inverse", inverse_power_iteration)):
    start = time.perf_counter()
    value, vector, iterations, residual = method(A, tol=1e-10)
    elapsed = time.perf_counter() - start
    print("{}: lambda={:.12g}, iterations={}, residual={:.3e}, time={:.6e}s".format(
        name, value, iterations, residual, elapsed))

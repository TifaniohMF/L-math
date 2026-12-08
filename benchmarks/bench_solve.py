"""Micro-benchmark indicatif, sans dépendance externe."""
import random
import statistics
import time

from mathlab.linalg import solve, residual_norm


def make_diagonally_dominant_system(n, seed=1234):
    rng = random.Random(seed)
    A = []
    for i in range(n):
        row = [rng.uniform(-1.0, 1.0) for _ in range(n)]
        row[i] += n + 1.0
        A.append(row)
    expected = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    b = [
        sum(A[i][j] * expected[j] for j in range(n))
        for i in range(n)
    ]
    return A, b


def main():
    print("MathLab benchmark — temps indicatifs")
    for n in (10, 20, 40, 60):
        A, b = make_diagonally_dominant_system(n)
        durations = []
        for _ in range(3):
            start = time.perf_counter()
            x = solve(A, b)
            durations.append(time.perf_counter() - start)
        print(
            "n={:>3} median={:.6f}s residual={:.3e}".format(
                n, statistics.median(durations), residual_norm(A, x, b)
            )
        )


if __name__ == "__main__":
    main()

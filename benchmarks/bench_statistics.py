from time import perf_counter
from lmath.statistics import describe, monte_carlo_integral

for n in (1000, 10000, 100000):
    data = [((i * 37) % 1000) / 10 for i in range(n)]
    start = perf_counter(); result = describe(data); elapsed = perf_counter() - start
    print("n={:>6} describe={:.6f}s mean={:.4f}".format(n, elapsed, result['mean']))

start = perf_counter()
value, error = monte_carlo_integral(lambda x: x*x, 0, 1, samples=100000, seed=42)
print("Monte-Carlo integral x^2: {:.8f}, stderr={:.3e}, time={:.6f}s".format(value,error,perf_counter()-start))

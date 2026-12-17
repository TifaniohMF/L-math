import math
import unittest
from lmath.statistics import (mean, variance, median, describe, normal_pdf,
    normal_cdf, binomial_pmf, poisson_pmf, confidence_interval_mean,
    monte_carlo_integral)

class StatisticsTests(unittest.TestCase):
    def test_descriptive(self):
        self.assertEqual(mean([1,2,3,4]), 2.5)
        self.assertAlmostEqual(variance([1,2,3,4]), 5/3)
        self.assertEqual(median([1,4,2,3]), 2.5)
        self.assertEqual(describe([1,2,3])['count'], 3)

    def test_distributions(self):
        self.assertAlmostEqual(normal_pdf(0), 1/math.sqrt(2*math.pi))
        self.assertAlmostEqual(normal_cdf(0), 0.5)
        self.assertAlmostEqual(binomial_pmf(2,4,0.5), 0.375)
        self.assertAlmostEqual(poisson_pmf(0,2), math.exp(-2))

    def test_interval(self):
        lo, hi = confidence_interval_mean([2,4,4,4,5,5,7,9])
        self.assertLess(lo, 5)
        self.assertGreater(hi, 5)

    def test_monte_carlo_reproducible_and_close(self):
        f = lambda x: x*x
        a, e = monte_carlo_integral(f, 0, 1, samples=50000, seed=7)
        b, _ = monte_carlo_integral(f, 0, 1, samples=50000, seed=7)
        self.assertEqual(a, b)
        self.assertLess(abs(a - 1/3), 0.01)
        self.assertGreater(e, 0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): mean([])
        with self.assertRaises(ValueError): variance([1])
        with self.assertRaises(ValueError): normal_pdf(0, sigma=0)
        with self.assertRaises(ValueError): monte_carlo_integral(lambda x:x,0,1,samples=0)

if __name__ == '__main__': unittest.main()

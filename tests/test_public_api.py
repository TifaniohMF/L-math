import unittest
import lmath


class PublicAPITests(unittest.TestCase):
    def test_version_is_stable_release(self):
        self.assertEqual(lmath.__version__, "1.0.0")

    def test_core_public_functions_are_importable(self):
        names = [
            "solve", "determinant", "power_iteration", "lagrange_evaluate",
            "differentiate", "integrate", "solve_ivp", "describe",
            "gradient_descent", "logistic_map", "life_simulate",
        ]
        for name in names:
            with self.subTest(name=name):
                self.assertTrue(callable(getattr(lmath, name)))

    def test_logistic_public_api(self):
        values = lmath.logistic_map(x0=0.2, r=2.0, steps=3)
        self.assertEqual(len(values), 3)
        self.assertAlmostEqual(values[-1], 0.4352)

    def test_life_public_api(self):
        initial = [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
        states = lmath.life_simulate(initial, generations=2)
        self.assertEqual(len(states), 3)
        self.assertEqual(states[0], initial)

    def test_cli_entrypoint_returns_success(self):
        from lmath.cli import main
        with self.assertRaises(SystemExit) as raised:
            main(["--version"])
        self.assertEqual(raised.exception.code, 0)


if __name__ == "__main__":
    unittest.main()

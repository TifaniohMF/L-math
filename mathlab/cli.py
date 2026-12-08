"""Interface en ligne de commande MathLab."""
import argparse
import json
import sys

from . import __version__
from .linalg import residual_norm, solve
from .errors import MathLabError


def _load_problem(path):
    with open(path, "r", encoding="utf-8") as stream:
        data = json.load(stream)
    if "A" not in data or "b" not in data:
        raise ValueError("Le JSON doit contenir les clés A et b")
    return data["A"], data["b"]


def run_solve(path):
    A, b = _load_problem(path)
    x = solve(A, b)
    error = residual_norm(A, x, b)
    print("MATHLAB v{}".format(__version__))
    print("=" * 36)
    print("Méthode : élimination de Gauss avec pivot partiel")
    print("Solution :")
    for index, value in enumerate(x, 1):
        print("  x{} = {:.10g}".format(index, value))
    print("Résidu ||Ax-b||2 = {:.6e}".format(error))


def run_demo():
    A = [[2, 1], [1, 3]]
    b = [5, 7]
    x = solve(A, b)
    print("MATHLAB v{}".format(__version__))
    print("Démonstration : résolution de Ax=b")
    print("A = [[2, 1], [1, 3]]")
    print("b = [5, 7]")
    print("x = [{:.6f}, {:.6f}]".format(x[0], x[1]))
    print("Résidu = {:.3e}".format(residual_norm(A, x, b)))


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="mathlab",
        description="Laboratoire de calcul mathématique"
    )
    parser.add_argument("--version", action="version", version=__version__)
    subparsers = parser.add_subparsers(dest="command")

    solve_parser = subparsers.add_parser("solve", help="Résoudre Ax=b depuis un JSON")
    solve_parser.add_argument("file", help="Chemin vers le fichier JSON")

    subparsers.add_parser("demo", help="Exécuter une démonstration")

    args = parser.parse_args(argv)
    try:
        if args.command == "solve":
            run_solve(args.file)
        elif args.command == "demo":
            run_demo()
        else:
            parser.print_help()
            return 0
    except (OSError, ValueError, json.JSONDecodeError, MathLabError) as exc:
        print("Erreur : {}".format(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

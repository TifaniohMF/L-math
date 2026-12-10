# MathLab

Laboratoire open source de calcul mathématique et scientifique.

**Version 0.2.0 : factorisation LU avec pivotement partiel.**

Fonctionnalités : opérations matricielles, élimination de Gauss, factorisation `PA=LU`, résolution par LU, réutilisation d'une factorisation, déterminant, CLI, tests et benchmark.

Python 3.8+, bibliothèque standard uniquement. Compatible Linux, Ubuntu et Termux si Python est disponible.

## Tester et utiliser

```bash
python -m unittest discover -s tests -v
python -m mathlab demo
python -m mathlab lu examples/system_3x3.json
python -m mathlab solve examples/system_2x2.json --method lu
python -m mathlab determinant examples/matrix_3x3.json
python benchmarks/bench_methods.py
```

Exemple bibliothèque :

```python
from mathlab.linalg import lu_factor, lu_solve
A = [[0.0, 2.0], [1.0, 1.0]]
b = [4.0, 3.0]
L, U, p = lu_factor(A)
x = lu_solve(L, U, p, b)
print(x)  # [1.0, 2.0]
```

Voir `docs/MATHEMATICAL_FOUNDATIONS.md`, `docs/ARCHITECTURE.md` et `docs/ROADMAP.md`.

Projet pédagogique et expérimental : ne pas utiliser comme solveur certifié pour des calculs critiques sans validation indépendante.

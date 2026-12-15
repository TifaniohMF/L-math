# Architecture MathLab v0.2.0

- `linalg.py` : algorithmes mathématiques indépendants de l'interface.
- `errors.py` : exceptions du domaine.
- `cli.py` : interface terminal.
- `tests/` : tests de correction et de cas limites.
- `benchmarks/` : mesures indicatives.
- `docs/` : théorie, architecture et feuille de route.

`lu_factor(A)` retourne `(L, U, permutation)` selon la convention `P A = L U`. `lu_solve` permet de réutiliser cette factorisation avec plusieurs seconds membres. Python reste l'implémentation de référence avant toute optimisation C ou C++.

## Module spectral

`mathlab/spectral.py` contient les itérations de puissance, le quotient de Rayleigh et le calcul du résidu propre. Les résolutions de l itération inverse réutilisent le solveur Gauss existant ; aucun inverse matriciel explicite n est construit.

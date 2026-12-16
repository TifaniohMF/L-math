# Architecture du projet

MathLab est organisé en modules Python indépendants, sans dépendance scientifique externe.

- `mathlab/linalg.py` : algèbre linéaire et factorisation LU.
- `mathlab/spectral.py` : itérations de puissance et puissance inverse.
- `mathlab/approximation.py` : interpolation et moindres carrés.
- `mathlab/numerical.py` : dérivation et quadrature numériques.
- `mathlab/cli.py` : interface en ligne de commande et lecture JSON.
- `mathlab/errors.py` : exceptions du projet.
- `tests/` : tests unitaires de non-régression et des méthodes nouvelles.
- `examples/` : données JSON utilisables directement.
- `benchmarks/` : scripts de mesures indicatives.
- `docs/` : fondements, architecture, calcul numérique et feuille de route.

Python est l'implémentation de référence. Une extension native ne sera envisagée qu'après identification d'un goulot d'étranglement par benchmark reproductible.

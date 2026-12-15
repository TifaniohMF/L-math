# Architecture de MathLab

MathLab est organisé en modules Python indépendants et une interface CLI légère.

- `mathlab/linalg.py` : matrices, systèmes linéaires, factorisation LU et déterminant.
- `mathlab/spectral.py` : méthodes itératives de calcul spectral.
- `mathlab/approximation.py` : interpolation et approximation polynomiale.
- `mathlab/cli.py` : chargement des exemples JSON et commandes utilisateur.
- `tests/` : validation unitaire des comportements numériques.
- `examples/` : données d'entrée reproductibles.
- `benchmarks/` : mesures exploratoires, sans seuil temporel imposé.
- `docs/` : fondements mathématiques, architecture et feuille de route.

Les modules de calcul n'effectuent pas d'accès réseau et ne dépendent pas de bibliothèques externes. Les fonctions retournent des objets Python standards. Les coefficients des polynômes sont exprimés par puissances croissantes.

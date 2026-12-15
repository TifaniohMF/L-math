# MathLab

Laboratoire open source de calcul mathématique et scientifique.

**Version 0.3.0 — méthodes spectrales.**

Fonctionnalités : algèbre matricielle, Gauss, factorisation `PA=LU`, résolution et déterminant, méthode de la puissance, itération inverse décalée, quotient de Rayleigh, résidu propre, CLI, tests et benchmarks.

Python 3.8+ ; bibliothèque standard uniquement ; conçu pour Linux, Ubuntu et Termux.

## Installation et validation

```bash
python -m unittest discover -s tests -v
python -m mathlab demo
python -m mathlab eigen examples/diagonal_3x3.json
python -m mathlab eigen examples/diagonal_3x3.json --method inverse
python -m mathlab eigen examples/diagonal_3x3.json --method inverse --shift 4.7
python benchmarks/bench_spectral.py
```

## Utilisation comme bibliothèque

```python
from mathlab.spectral import power_iteration, inverse_power_iteration
A = [[2, 0, 0], [0, 5, 0], [0, 0, 9]]
print(power_iteration(A))             # valeur propre dominante : 9
print(inverse_power_iteration(A))     # valeur propre de plus petit module : 2
```

Les fonctions retournent `(valeur_propre, vecteur_propre, iterations, residu)`. Voir `docs/MATHEMATICAL_FOUNDATIONS.md` pour les hypothèses et limites.

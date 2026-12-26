"""Simulations légères de systèmes dynamiques et d'automates cellulaires.

Aucune dépendance externe : les fonctions retournent des listes Python
faciles à analyser, exporter ou visualiser avec un outil tiers.
"""
import math


def logistic_map(x0, r, steps, discard=0):
    """Calcule x[n+1] = r*x[n]*(1-x[n]).

    Retourne les ``steps`` valeurs après la période transitoire ``discard``.
    L'état initial doit appartenir à [0, 1], r à [0, 4] et les nombres
    d'itérations doivent être des entiers non négatifs.
    """
    x = float(x0)
    r = float(r)
    if not math.isfinite(x) or not 0.0 <= x <= 1.0:
        raise ValueError("x0 doit être fini et appartenir à [0, 1]")
    if not math.isfinite(r) or not 0.0 <= r <= 4.0:
        raise ValueError("r doit être fini et appartenir à [0, 4]")
    if not isinstance(steps, int) or isinstance(steps, bool) or steps < 0:
        raise ValueError("steps doit être un entier positif ou nul")
    if not isinstance(discard, int) or isinstance(discard, bool) or discard < 0:
        raise ValueError("discard doit être un entier positif ou nul")
    for _ in range(discard):
        x = r * x * (1.0 - x)
    values = []
    for _ in range(steps):
        values.append(x)
        x = r * x * (1.0 - x)
    return values


def logistic_lyapunov_exponent(x0, r, steps=1000, discard=100):
    """Estime l'exposant de Lyapunov de la suite logistique.

    Une valeur négative indique typiquement une orbite stable, une valeur
    positive une sensibilité aux conditions initiales. La valeur proche de
    zéro demande une interprétation prudente (bifurcations/ orbites neutres).
    """
    orbit = logistic_map(x0, r, steps, discard)
    if steps == 0:
        raise ValueError("steps doit être strictement positif")
    total = 0.0
    x = float(x0)
    for _ in range(discard):
        x = r * x * (1.0 - x)
    for _ in range(steps):
        derivative = abs(r * (1.0 - 2.0 * x))
        if derivative == 0.0:
            return float("-inf")
        total += math.log(derivative)
        x = r * x * (1.0 - x)
    return total / steps


def life_step(grid):
    """Calcule une génération du Jeu de la vie de Conway.

    Grille finie avec bords morts (pas de condition périodique).
    Les cellules sont représentées par 0 (morte) ou 1 (vivante).
    """
    if not isinstance(grid, (list, tuple)) or not grid:
        raise ValueError("grid doit être une grille non vide")
    rows = len(grid)
    if not isinstance(grid[0], (list, tuple)) or not grid[0]:
        raise ValueError("La grille doit avoir au moins une colonne")
    cols = len(grid[0])
    if any(not isinstance(row, (list, tuple)) or len(row) != cols for row in grid):
        raise ValueError("La grille doit être rectangulaire")
    if any(cell not in (0, 1, False, True) for row in grid for cell in row):
        raise ValueError("Les cellules doivent valoir 0 ou 1")
    result = [[0 for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            neighbors = 0
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    if di == 0 and dj == 0:
                        continue
                    ni, nj = i + di, j + dj
                    if 0 <= ni < rows and 0 <= nj < cols:
                        neighbors += int(grid[ni][nj])
            alive = bool(grid[i][j])
            result[i][j] = int(neighbors == 3 or (alive and neighbors == 2))
    return result


def life_simulate(initial_grid, generations):
    """Retourne l'état initial puis chaque génération simulée."""
    if not isinstance(generations, int) or isinstance(generations, bool) or generations < 0:
        raise ValueError("generations doit être un entier positif ou nul")
    states = [[list(row) for row in initial_grid]]
    for _ in range(generations):
        states.append(life_step(states[-1]))
    return states

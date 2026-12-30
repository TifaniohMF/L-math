# Référence de l'API publique

Cette page décrit les fonctions exportées par `lmath`. Les signatures détaillées et les paramètres exacts restent consultables dans les docstrings des modules.

## Installation

```bash
python -m pip install .
```

Puis, depuis n'importe quel répertoire :

```bash
lmath --help
lmath --version
```

## Algèbre linéaire

| Fonction | Rôle |
|---|---|
| `solve(A, b)` | Résout un système linéaire par élimination de Gauss avec pivotement. |
| `lu_factor(A)` | Calcule une factorisation avec pivotement, selon la convention `P A = L U`. |
| `lu_solve(L, U, permutation, b)` | Résout un système à partir d'une factorisation LU existante. |
| `determinant(A)` | Calcule le déterminant d'une matrice carrée. |
| `matvec(A, x)` | Calcule le produit matrice-vecteur. |
| `matrix_multiply(A, B)` | Calcule le produit de deux matrices compatibles. |
| `residual_norm(A, x, b)` | Calcule la norme du résidu `A x - b`. |

## Méthodes spectrales

| Fonction | Rôle |
|---|---|
| `power_iteration(A, x0, ...)` | Approxime la valeur propre dominante en module. |
| `inverse_power_iteration(A, x0, shift, ...)` | Approxime une valeur propre proche du décalage fourni. |
| `rayleigh_quotient(A, x)` | Calcule le quotient de Rayleigh. |
| `eigen_residual(A, x, eigenvalue)` | Calcule le résidu d'un couple propre. |

## Approximation et calcul numérique

| Fonction | Rôle |
|---|---|
| `lagrange_evaluate(x, y, point)` | Évalue l'interpolant de Lagrange. |
| `newton_coefficients(x, y)` | Calcule les différences divisées de Newton. |
| `newton_evaluate(x, y, point)` | Évalue l'interpolant de Newton. |
| `polynomial_least_squares(x, y, degree)` | Ajuste un polynôme par moindres carrés. |
| `differentiate(coefficients, x, ...)` | Approxime une dérivée par différences finies. |
| `integrate(coefficients, a, b, ...)` | Approxime une intégrale par quadrature composite. |

## EDO, statistiques, optimisation et simulation

| Fonction | Rôle |
|---|---|
| `solve_ivp(f, t0, y0, t_end, steps, method)` | Résout un problème à valeur initiale avec Euler, Heun ou RK4. |
| `mean`, `median`, `variance`, `standard_deviation`, `describe` | Statistiques descriptives. |
| `normal_pdf`, `normal_cdf`, `binomial_pmf`, `poisson_pmf` | Fonctions de lois usuelles. |
| `confidence_interval_mean` | Intervalle de confiance normal pour une moyenne. |
| `monte_carlo_integral` | Estimation Monte-Carlo d'une intégrale unidimensionnelle. |
| `quadratic_value`, `quadratic_gradient` | Valeur et gradient d'une fonction quadratique. |
| `numerical_gradient` | Approximation du gradient par différences finies. |
| `gradient_descent` | Descente de gradient avec recherche linéaire facultative et bornes boîte. |
| `logistic_map` | Itérations de la suite logistique. |
| `logistic_lyapunov_exponent` | Estimation de l'exposant de Lyapunov de la suite logistique. |
| `life_step`, `life_simulate` | Une étape ou plusieurs générations du Jeu de la vie. |

## Conventions et limites

- Les matrices et vecteurs sont représentés par des listes Python.
- Les calculs utilisent les flottants Python (`float`) ; ils ne garantissent pas l'arithmétique exacte.
- Les méthodes itératives dépendent de leurs tolérances, de leurs initialisations et des hypothèses mathématiques applicables.
- Les fonctions lèvent `ValueError` ou les exceptions spécialisées de `lmath.errors` lorsque les entrées sont invalides ou les dimensions incompatibles.
- Les fonctions et algorithmes ne constituent pas un logiciel certifié pour des calculs critiques.

Pour les hypothèses et démonstrations, consulter les pages spécialisées dans `docs/`.

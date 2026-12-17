<div align="center">
  <img src="assets/l-math-cover.png" alt="Illustration scientifique de L-math" width="100%">
  <h1>L-math</h1>
  <p><strong>Explore mathematics. Compute with care. Understand every result.</strong></p>
  <p>
    <img alt="Version" src="https://img.shields.io/badge/version-0.7.0-2563eb">
    <img alt="Python" src="https://img.shields.io/badge/Python-3.8%2B-3776AB">
    <img alt="License" src="https://img.shields.io/badge/license-MIT-22c55e">
    <img alt="Dependencies" src="https://img.shields.io/badge/runtime%20dependencies-none-8b5cf6">
  </p>
  <p><em>A lightweight, open-source laboratory for numerical mathematics, probability and statistics.</em></p>
</div>

**L-math** est un outil Python libre destiné aux étudiants, enseignants, autodidactes et développeurs qui souhaitent expérimenter les mathématiques appliquées avec des méthodes transparentes et vérifiables. Le projet réunit algèbre linéaire, méthodes spectrales, approximation, calcul numérique, équations différentielles et, depuis cette version, probabilités et statistiques.

> **Nouveau dans v0.7.0 :** le projet adopte le nom **L-math** et ajoute les statistiques descriptives, quelques lois usuelles, un intervalle de confiance normal et une intégration Monte-Carlo reproductible.

## Pourquoi utiliser L-math ?

- **Léger :** le cœur du projet repose sur la bibliothèque standard de Python.
- **Pédagogique :** les méthodes sont documentées et les formules sont explicitées.
- **Vérifiable :** des tests unitaires accompagnent les algorithmes.
- **Utilisable en terminal ou en Python :** choisissez une commande rapide ou appelez directement les fonctions.
- **Portable :** conçu pour Linux, Windows, macOS et Termux/Android avec Python compatible.

L-math est un projet éducatif et expérimental. Il ne remplace pas un logiciel scientifique spécialisé pour les calculs industriels ou les problèmes numériques critiques.

## Démarrage en 2 minutes

### Prérequis

- Python **3.8 ou supérieur**.
- Aucun paquet Python externe requis pour les fonctionnalités fournies.
- Un terminal (Linux, macOS, Windows ou Termux).

### Télécharger

Clonez le dépôt (remplacez l'URL par celle de votre fork ou dépôt) :

```bash
git clone https://github.com/<YOUR-USERNAME>/L-math.git
cd L-math
```

Vous pouvez aussi télécharger l'archive ZIP d'une release, l'extraire, puis entrer dans le dossier `L-math-v0.7.0`.

### Vérifier et lancer

```bash
python --version
python -m lmath --version
python -m lmath --help
python -m lmath demo
```

Aucune installation `pip install` n'est nécessaire pour lancer les commandes depuis la racine du projet.

## Nouveautés : probabilités et statistiques

### 1. Statistiques descriptives

Préparez un fichier JSON contenant une liste `data` :

```json
{
  "data": [12.4, 13.1, 11.8, 14.0, 12.7, 13.5, 12.9, 13.2]
}
```

Puis exécutez :

```bash
python -m lmath stats examples/sample_data.json
```

La commande affiche l'effectif, la moyenne, la médiane, les valeurs minimale et maximale, la variance empirique corrigée et l'écart-type empirique. Elle fournit aussi un intervalle de confiance normal bilatéral à 95 % par défaut.

Pour choisir un autre niveau de confiance :

```bash
python -m lmath stats examples/sample_data.json --confidence 0.99
```

### 2. Lois de probabilité depuis Python

```python
from lmath import normal_pdf, normal_cdf, binomial_pmf, poisson_pmf

print(normal_pdf(0.0))          # densité N(0, 1) en 0
print(normal_cdf(1.96))         # P(Z <= 1.96)
print(binomial_pmf(2, 4, 0.5))  # P(X = 2), X ~ Bin(4, 0.5)
print(poisson_pmf(3, 2.0))     # P(X = 3), X ~ Pois(2)
```

### 3. Intégration par Monte-Carlo

Pour approximer \(\int_0^1 x^2\,dx = 1/3\), lancez :

```bash
python -m lmath monte-carlo examples/monte_carlo_polynomial.json \
  --a 0 --b 1 --samples 50000 --seed 42
```

Le résultat contient une estimation et une erreur-type estimée. L'option `--seed` rend l'expérience reproductible : mêmes paramètres et même graine donnent la même suite pseudo-aléatoire.

## Fonctionnalités disponibles

| Domaine | Outils |
|---|---|
| Algèbre linéaire | Élimination de Gauss, factorisation LU avec pivotement, déterminant |
| Méthodes spectrales | Méthode de la puissance, puissance inverse avec décalage |
| Approximation | Interpolation de Lagrange et Newton, moindres carrés |
| Calcul numérique | Différences finies, rectangles, point milieu, trapèzes, Simpson |
| Équations différentielles | Euler explicite, Heun, Runge–Kutta classique d'ordre 4 |
| Statistiques | Moyenne, médiane, variance, écart-type, résumé statistique, IC normal |
| Probabilités | Densité et fonction de répartition normale, masses binomiale et Poisson |
| Simulation | Estimation d'intégrale par Monte-Carlo avec graine contrôlable |

## Autres exemples en ligne de commande

```bash
# Résoudre un système linéaire par LU
python -m lmath solve examples/system_3x3.json --method lu

# Calculer un déterminant
python -m lmath determinant examples/matrix_3x3.json

# Approximer une valeur propre dominante
python -m lmath eigen examples/diagonal_3x3.json --method power

# Interpoler avec Newton
python -m lmath interpolate examples/interpolation.json --method newton --at 1.5

# Ajuster un polynôme aux données
python -m lmath fit examples/measurements.json --degree 1

# Dériver et intégrer numériquement
python -m lmath differentiate examples/polynomial.json --at 2 --method central
python -m lmath integrate examples/polynomial.json --a 0 --b 2 --n 100 --method simpson

# Résoudre une EDO avec RK4
python -m lmath ode examples/ode_decay.json --method rk4 --steps 100
```

Toutes les options sont consultables avec `python -m lmath <commande> --help`.

## Utiliser L-math comme bibliothèque

```python
from lmath import describe, confidence_interval_mean, monte_carlo_integral

measurements = [12.4, 13.1, 11.8, 14.0, 12.7]
print(describe(measurements))
print(confidence_interval_mean(measurements, confidence=0.95))

estimate, standard_error = monte_carlo_integral(
    lambda x: x * x, 0.0, 1.0, samples=100_000, seed=42
)
print(estimate, standard_error)
```

## Vérifier l'installation

Depuis le dossier racine :

```bash
python -m unittest discover -s tests -v
```

Les benchmarks sont facultatifs :

```bash
python benchmarks/bench_statistics.py
python benchmarks/bench_ode.py
```

Les durées dépendent du matériel et de la charge. Elles ne sont pas des garanties de performance ; comparez les méthodes sur une même machine.

## Arborescence

```text
L-math/
├── assets/       # Illustration du projet
├── benchmarks/  # Expériences de performance
├── docs/         # Fondements mathématiques et architecture
├── examples/     # Fichiers d'entrée prêts à l'emploi
├── lmath/        # Bibliothèque Python et interface CLI
├── tests/        # Tests unitaires
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Migration depuis MathLab

À partir de v0.7.0, le nom du projet et le nom du module Python deviennent **L-math** :

| Ancien usage | Nouvel usage |
|---|---|
| `python -m mathlab ...` | `python -m lmath ...` |
| `from mathlab import ...` | `from lmath import ...` |
| Dossier `mathlab/` | Dossier `lmath/` |
| Dépôt `MathLab` | Dépôt `L-math` |

Cette migration change le nom du module importable. Les anciennes instructions `mathlab` ne fonctionneront donc plus telles quelles. Les méthodes et fonctionnalités antérieures sont conservées dans la mesure du possible.

## Compatibilité et limites connues

- Les calculs reposent sur les nombres flottants Python : les erreurs d'arrondi restent possibles.
- L'intervalle de confiance fourni utilise l'approximation normale. Lorsque l'écart-type de la population est inconnu, il remplace celui-ci par l'écart-type empirique et n'utilise pas la loi de Student ; prudence pour les petits échantillons.
- Les distributions implémentées sont des fonctions de masse/densité et de répartition ciblées, pas un moteur général de lois statistiques.
- Monte-Carlo fournit une estimation stochastique et une erreur-type estimée, pas une borne déterministe de l'erreur.
- Le solveur d'EDO est scalaire, à pas fixe et explicite ; il n'est pas adapté à tous les systèmes raides.
- Le module reste volontairement léger et ne vise pas à remplacer NumPy, SciPy, R ou un environnement de calcul formel.

## Contribuer

Les contributions sont les bienvenues : correction de bugs, nouveaux exemples, documentation, tests ou méthodes numériques. Avant une proposition de modification :

1. Créez une branche dédiée.
2. Ajoutez un test pour tout nouveau comportement.
3. Exécutez `python -m unittest discover -s tests -v`.
4. Documentez les hypothèses mathématiques et les limites numériques.
5. Ouvrez une Pull Request décrivant le changement et sa validation.

## Roadmap

- [x] v0.1 — Fondations et systèmes linéaires
- [x] v0.2 — Factorisation LU
- [x] v0.3 — Méthodes spectrales
- [x] v0.4 — Interpolation et moindres carrés
- [x] v0.5 — Calcul différentiel et intégral numérique
- [x] v0.6 — Équations différentielles ordinaires
- [x] v0.7 — Probabilités, statistiques et Monte-Carlo
- [ ] v0.8 — Optimisation numérique
- [ ] v0.9 — Simulation scientifique
- [ ] v1.0 — Stabilisation de l'API et corpus de validation
- [ ] v2.x — Extensions C/C++ après mesures de performance

## Licence

L-math est distribué sous licence MIT. Consultez le fichier [`LICENSE`](LICENSE).

---

<div align="center">
  <sub>Built for learning, experimentation and reproducible numerical work.</sub>
</div>

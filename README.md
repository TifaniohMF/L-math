<div align="center">
  <img src="assets/l-math-cover.png" alt="Illustration scientifique de L-math" width="100%">
  <h1>L-math</h1>
  <p><strong>Explore mathematics. Compute with care. Understand every result.</strong></p>
  <p>
    <img alt="Version 0.9.0" src="https://img.shields.io/badge/version-0.9.0-2563eb">
    <img alt="Python 3.8+" src="https://img.shields.io/badge/Python-3.8%2B-3776AB">
    <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-22c55e">
    <img alt="No runtime dependencies" src="https://img.shields.io/badge/runtime%20dependencies-none-8b5cf6">
  </p>
  <p><em>Un laboratoire léger de mathématiques appliquées, conçu pour apprendre, expérimenter et vérifier des méthodes numériques.</em></p>
</div>

**L-math** est une bibliothèque Python open source qui rassemble des méthodes de calcul scientifique dans un seul projet accessible. Elle s'adresse aux étudiants, enseignants, autodidactes et développeurs qui souhaitent effectuer des calculs, comprendre les algorithmes et reproduire des expériences mathématiques.

L-math fonctionne avec la bibliothèque standard de Python : aucune installation de NumPy, SciPy ou autre bibliothèque scientifique n'est nécessaire pour les fonctionnalités livrées. Le projet privilégie la lisibilité, les tests et l'explication des méthodes plutôt que la performance d'un logiciel scientifique industriel.

> **Nouveauté 0.9.0 :** simulation de la suite logistique et du Jeu de la vie de Conway, avec estimation pédagogique de l'exposant de Lyapunov.

---

## Sommaire

- [À quoi sert L-math ?](#à-quoi-sert-l-math-)
- [Démarrage en 3 minutes](#démarrage-en-3-minutes)
- [Nouveautés 0.9.0](#nouveautés-090--simulation-scientifique)
- [Fonctionnalités](#fonctionnalités)
- [Exemples de commandes](#exemples-de-commandes)
- [Utiliser la bibliothèque Python](#utiliser-la-bibliothèque-python)
- [Installation selon votre système](#installation-selon-votre-système)
- [Tests et benchmarks](#tests-et-benchmarks)
- [Organisation du dépôt](#organisation-du-dépôt)
- [Limites et précision numérique](#limites-et-précision-numérique)
- [Contribuer](#contribuer)
- [Licence et feuille de route](#licence-et-feuille-de-route)

## À quoi sert L-math ?

| Votre besoin | Ce que vous trouverez dans L-math |
|---|---|
| Résoudre des problèmes de calcul | Des fonctions Python et des commandes terminal |
| Comprendre les algorithmes | Des explications mathématiques dans `docs/` |
| Vérifier vos résultats | Des tests unitaires, résidus et mesures d'erreur |
| Expérimenter des modèles | Des exemples reproductibles dans `examples/` |
| Travailler sur un appareil modeste | Un projet léger, sans dépendance scientifique externe |
| Étudier le code | Des modules courts, séparés par domaine mathématique |

L-math peut servir de support de cours, de laboratoire personnel ou de base pour des contributions open source. Il ne cherche pas à remplacer NumPy, SciPy, MATLAB, Mathematica ou les logiciels spécialisés de calcul scientifique.

## Démarrage en 3 minutes

### Prérequis

- Python **3.8 ou supérieur**.
- Un terminal (Linux, macOS, Windows ou Termux/Android).
- Aucun paquet Python externe requis.

### 1. Télécharger le projet

Téléchargez l'archive ZIP de la release `v0.9.0` depuis la page Releases de votre dépôt GitHub, puis extrayez-la. Vous pouvez aussi cloner le dépôt :

```bash
git clone https://github.com/<VOTRE_COMPTE>/L-math.git
cd L-math
```

Remplacez `<VOTRE_COMPTE>` par le nom du compte ou de l'organisation qui héberge réellement le dépôt.

### 2. Vérifier que L-math démarre

```bash
python --version
python -m lmath --version
python -m lmath --help
```

### 3. Lancer votre première simulation

Suite logistique :

```bash
python -m lmath logistic examples/logistic_map.json --steps 12 --discard 100
```

Jeu de la vie :

```bash
python -m lmath life examples/life_blinker.json --generations 4
```

Si ces commandes affichent les itérations et les grilles, votre installation fonctionne.

## Nouveautés 0.9.0 : simulation scientifique

### Suite logistique

Le modèle logistique est une dynamique discrète définie par :

\[
x_{n+1}=r x_n(1-x_n), \qquad x_0\in[0,1],\quad r\in[0,4].
\]

Il permet d'étudier comment le comportement d'une suite dépend du paramètre \(r\) : convergence vers un point fixe, cycles ou comportements chaotiques. Le paramètre `discard` permet d'ignorer une période transitoire avant de retourner les valeurs étudiées.

La fonction `logistic_lyapunov_exponent` fournit une estimation numérique de :

\[
\lambda \approx \frac{1}{N}\sum_{n=0}^{N-1}
\log\left|r(1-2x_n)\right|.
\]

Une valeur négative est généralement associée à une orbite stable ; une valeur positive indique une sensibilité aux conditions initiales. Cette estimation dépend du transitoire et du nombre d'itérations : elle ne constitue pas, à elle seule, une preuve de chaos.

Exécuter l'exemple :

```bash
python -m lmath logistic examples/logistic_map.json --steps 20 --discard 100
```

Le fichier JSON contient :

```json
{
  "model": "logistic",
  "x0": 0.2,
  "r": 3.2
}
```

### Jeu de la vie de Conway

Le Jeu de la vie est un automate cellulaire où chaque cellule est soit morte (`0`), soit vivante (`1`). Une cellule possède jusqu'à huit voisines. Les règles sont :

1. Une cellule morte devient vivante si elle possède exactement trois voisines vivantes.
2. Une cellule vivante survit si elle possède deux ou trois voisines vivantes.
3. Dans les autres cas, la cellule meurt.

L'exemple `life_blinker.json` contient un motif oscillant de période deux :

```bash
python -m lmath life examples/life_blinker.json --generations 4
```

Dans le terminal, `#` représente une cellule vivante et `.` une cellule morte. La simulation utilise une grille finie à bords morts.

Les détails mathématiques et les limites sont décrits dans [`docs/SIMULATION.md`](docs/SIMULATION.md).

## Fonctionnalités

| Domaine | Méthodes disponibles |
|---|---|
| Algèbre linéaire | Élimination de Gauss, factorisation LU avec pivotement, déterminant, résolution de systèmes |
| Méthodes spectrales | Méthode de la puissance, puissance inverse avec décalage, quotient de Rayleigh, résidu propre |
| Approximation | Interpolation de Lagrange et Newton, moindres carrés polynomiaux |
| Calcul numérique | Différences finies, rectangles, point milieu, trapèzes, Simpson |
| Équations différentielles | Euler explicite, Heun, Runge–Kutta classique d'ordre 4 |
| Probabilités et statistiques | Statistiques descriptives, loi normale, loi binomiale, loi de Poisson, intervalle de confiance normal |
| Simulation | Intégration Monte-Carlo, suite logistique, exposant de Lyapunov estimé, automate cellulaire de Conway |
| Optimisation | Descente de gradient, recherche d'Armijo, projection sur contraintes boîte, gradient numérique |

## Exemples de commandes

Toutes les commandes disposent d'une aide dédiée via `--help`.

```bash
# Démonstration générale
python -m lmath demo

# Système linéaire et déterminant
python -m lmath solve examples/system_3x3.json --method lu
python -m lmath determinant examples/matrix_3x3.json

# Valeur propre dominante
python -m lmath eigen examples/diagonal_3x3.json --method power

# Interpolation et ajustement polynomial
python -m lmath interpolate examples/interpolation.json --method newton --at 1.5
python -m lmath fit examples/measurements.json --degree 1

# Dérivation et intégration
python -m lmath differentiate examples/polynomial.json --at 2 --method central
python -m lmath integrate examples/polynomial.json --a 0 --b 2 --n 100 --method simpson

# Équation différentielle
python -m lmath ode examples/ode_decay.json --method rk4 --steps 100

# Statistiques et Monte-Carlo
python -m lmath stats examples/sample_data.json --confidence 0.95
python -m lmath monte-carlo examples/monte_carlo_polynomial.json --a 0 --b 1 --samples 50000 --seed 42

# Optimisation
python -m lmath minimize examples/quadratic_2d.json

# Simulation
python -m lmath logistic examples/logistic_map.json --steps 20 --discard 100
python -m lmath life examples/life_blinker.json --generations 4
```

## Utiliser la bibliothèque Python

Les fonctions peuvent être appelées directement depuis vos propres scripts.

### Suite logistique

```python
from lmath import logistic_map, logistic_lyapunov_exponent

values = logistic_map(x0=0.2, r=3.2, steps=100, discard=100)
exponent = logistic_lyapunov_exponent(
    x0=0.2, r=3.2, steps=1000, discard=100
)

print("Premières valeurs :", values[:5])
print("Exposant estimé :", exponent)
```

### Jeu de la vie

```python
from lmath import life_simulate

initial = [
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0],
]

states = life_simulate(initial, generations=4)
print("Nombre d'états, état initial compris :", len(states))
print("État après 4 générations :", states[-1])
```

Les principales fonctions publiques sont `logistic_map`, `logistic_lyapunov_exponent`, `life_step` et `life_simulate`.

## Installation selon votre système

### Linux / Ubuntu

```bash
sudo apt update
sudo apt install python3 git

git clone https://github.com/<VOTRE_COMPTE>/L-math.git
cd L-math
python3 -m lmath --help
python3 -m unittest discover -s tests -v
```

### Termux / Android

```bash
pkg update
pkg install python git

git clone https://github.com/<VOTRE_COMPTE>/L-math.git
cd L-math
python -m lmath --help
python -m unittest discover -s tests -v
```

Aucune compilation native n'est nécessaire. Le projet convient aux environnements modestes, mais les performances dépendent de la taille des matrices, des grilles et du nombre d'itérations.

### Windows

Installez Python 3.8 ou supérieur, extrayez l'archive, puis ouvrez PowerShell dans le dossier du projet :

```powershell
py -m lmath --help
py -m unittest discover -s tests -v
```

## Tests et benchmarks

Lancer l'ensemble des tests :

```bash
python -m unittest discover -s tests -v
```

Quelques benchmarks disponibles :

```bash
python benchmarks/bench_solve.py
python benchmarks/bench_ode.py
python benchmarks/bench_statistics.py
```

Les benchmarks sont indicatifs. Pour une comparaison fiable, utilisez le même appareil, la même version de Python, les mêmes données et plusieurs répétitions. Les temps obtenus sur une machine ne prédisent pas ceux d'un téléphone.

## Organisation du dépôt

```text
L-math/
├── assets/          # Illustration du projet
├── benchmarks/      # Scripts de mesure
├── docs/            # Documentation mathématique et architecture
├── examples/        # Exemples JSON exécutables
├── lmath/           # Bibliothèque Python et interface CLI
├── tests/           # Tests unitaires
├── CHANGELOG.md     # Historique des versions
├── LICENSE          # Licence MIT
└── README.md        # Guide d'accueil et d'utilisation
```

## Limites et précision numérique

- Les calculs utilisent les nombres flottants Python : les erreurs d'arrondi sont possibles.
- L-math est un projet pédagogique et expérimental, pas un logiciel certifié pour des décisions critiques.
- La méthode d'optimisation actuelle cible les fonctions quadratiques différentiables et des contraintes de type boîte.
- Les méthodes EDO sont explicites et à pas fixe ; elles ne conviennent pas automatiquement aux problèmes raides.
- Les intervalles de confiance statistiques sont basés sur une approximation normale.
- La simulation logistique est déterministe et limitée au domaine \(x_0\in[0,1]\), \(r\in[0,4]\).
- Le Jeu de la vie utilise une grille finie avec bords morts ; les conditions périodiques ne sont pas encore disponibles.

Les résultats numériques doivent être interprétés avec les hypothèses et les limites de chaque méthode. Les pages de `docs/` détaillent les fondements et les conventions retenues.

## Contribuer

Les contributions sont les bienvenues : correction de bugs, tests supplémentaires, documentation, exemples ou nouvelles méthodes.

1. Forkez le dépôt.
2. Créez une branche dédiée : `git switch -c feat/ma-fonctionnalite`.
3. Ajoutez ou adaptez les tests.
4. Vérifiez le projet : `python -m unittest discover -s tests -v`.
5. Décrivez clairement les hypothèses mathématiques et les limites de votre contribution.
6. Ouvrez une Pull Request.

Avant de proposer un nouvel algorithme, privilégiez une implémentation lisible, une explication mathématique et un test sur un cas connu.

## Licence et feuille de route

L-math est distribué sous licence **MIT**. Consultez [`LICENSE`](LICENSE) pour les conditions de réutilisation.

Voir [`docs/ROADMAP.md`](docs/ROADMAP.md) pour les prochaines étapes. La cible après cette version est la stabilisation de l'API, l'amélioration de la documentation et l'ajout de tests de référence avant L-math 1.0.0.

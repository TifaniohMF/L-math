<div align="center">
  <img src="assets/l-math-cover.png" alt="Illustration scientifique de L-math" width="100%">
  <h1>L-math</h1>
  <p><strong>Explore mathematics. Compute with care. Understand every result.</strong></p>
  <p>
    <img alt="Version 1.0.0" src="https://img.shields.io/badge/version-1.0.0-2563eb">
    <img alt="Python 3.8+" src="https://img.shields.io/badge/Python-3.8%2B-3776AB">
    <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-22c55e">
    <img alt="No runtime dependencies" src="https://img.shields.io/badge/runtime%20dependencies-none-8b5cf6">
  </p>
  <p><em>Un laboratoire léger de mathématiques appliquées pour apprendre, expérimenter et vérifier des méthodes numériques.</em></p>
</div>

**L-math 1.0.0 est la première version stable du projet.** Il rassemble des méthodes de mathématiques numériques dans une bibliothèque Python et une interface en ligne de commande. Le projet est destiné aux étudiants, enseignants, autodidactes et développeurs qui veulent exécuter des calculs, étudier les algorithmes et reproduire des expériences.

L-math n'a aucune dépendance scientifique externe à l'exécution : il utilise la bibliothèque standard Python. Il privilégie la lisibilité et les tests plutôt que les performances d'un logiciel de calcul industriel. Il ne remplace pas NumPy, SciPy, MATLAB ou Mathematica et n'est pas certifié pour des décisions critiques.

## Sommaire

- [Ce que vous pouvez faire](#ce-que-vous-pouvez-faire)
- [Installation](#installation)
- [Démarrage rapide](#démarrage-rapide)
- [Exemples pratiques](#exemples-pratiques)
- [Utiliser L-math dans Python](#utiliser-l-math-dans-python)
- [Tests et qualité](#tests-et-qualité)
- [Structure du projet](#structure-du-projet)
- [Précision et limites](#précision-et-limites)
- [Documentation et contribution](#documentation-et-contribution)

## Ce que vous pouvez faire

| Domaine | Fonctionnalités | Exemple de besoin |
|---|---|---|
| Algèbre linéaire | Gauss, LU avec pivotement, déterminant | Résoudre `Ax=b` et mesurer le résidu |
| Méthodes spectrales | Puissance, puissance inverse, quotient de Rayleigh | Approcher une valeur propre dominante |
| Approximation | Lagrange, Newton, moindres carrés | Interpoler ou ajuster des données |
| Calcul numérique | Différences finies, rectangles, trapèzes, Simpson | Approcher dérivées et intégrales |
| Équations différentielles | Euler, Heun, RK4 | Résoudre un problème à valeur initiale |
| Statistiques | Statistiques descriptives, lois usuelles, IC normal | Résumer un échantillon |
| Monte-Carlo | Intégration aléatoire reproductible | Estimer une intégrale avec une graine fixée |
| Optimisation | Descente de gradient, Armijo, contraintes boîte | Minimiser une fonction quadratique |
| Simulation | Suite logistique, Lyapunov estimé, Jeu de la vie | Étudier une dynamique discrète |

## Installation

### Prérequis

- Python **3.8 ou supérieur**.
- Linux, macOS, Windows ou Termux/Android.
- Aucun paquet scientifique externe requis.

### Option A — Télécharger une release

1. Ouvrez l'onglet **Releases** du dépôt GitHub.
2. Téléchargez `L-math-v1.0.0.zip` si cet asset est disponible dans la release.
3. Extrayez l'archive et ouvrez un terminal dans le dossier extrait.

### Option B — Cloner le dépôt

```bash
git clone <URL_DU_DEPOT>
cd <DOSSIER_DU_DEPOT>
```

Remplacez les deux éléments entre chevrons par l'adresse réelle et le nom du dossier de votre dépôt. L'URL n'est volontairement pas prédéfinie ici.

### Installer L-math comme paquet local (recommandé)

Depuis la racine du projet :

```bash
python -m pip install .
```

La commande `lmath` devient alors disponible dans l'environnement Python actif. Pour une utilisation sans installation, `python -m lmath` fonctionne directement depuis la racine du projet.

Sur Termux :

```bash
pkg update
pkg install python git
python --version
```

## Démarrage rapide

Depuis la racine du projet :

```bash
python -m lmath --version
python -m lmath --help
python -m lmath demo
```

Après installation avec `python -m pip install .` :

```bash
lmath --version
lmath --help
lmath demo
```

Pour vérifier votre installation complète :

```bash
python -m unittest discover -s tests -v
```

## Exemples pratiques

Les fichiers de `examples/` sont des entrées JSON prêtes à être utilisées.

```bash
# Résoudre un système linéaire
python -m lmath solve examples/system_3x3.json --method lu

# Calculer un déterminant
python -m lmath determinant examples/matrix_3x3.json

# Approcher une valeur propre
python -m lmath eigen examples/diagonal_3x3.json --method power

# Évaluer un interpolant de Newton
python -m lmath interpolate examples/interpolation.json --method newton --at 1.5

# Ajuster un polynôme de degré 1
python -m lmath fit examples/measurements.json --degree 1

# Calcul différentiel et intégral
python -m lmath differentiate examples/polynomial.json --at 2 --method central
python -m lmath integrate examples/polynomial.json --a 0 --b 2 --n 100 --method simpson

# Résoudre une EDO avec RK4
python -m lmath ode examples/ode_decay.json --method rk4 --steps 100

# Statistiques et simulation Monte-Carlo
python -m lmath stats examples/sample_data.json
python -m lmath monte-carlo examples/monte_carlo_polynomial.json --a 0 --b 1 --samples 50000 --seed 42

# Optimisation et systèmes dynamiques
python -m lmath minimize examples/quadratic_2d.json
python -m lmath logistic examples/logistic_map.json --steps 20 --discard 100
python -m lmath life examples/life_blinker.json --generations 4
```

Chaque commande accepte `--help`. Les formats d'entrée sont illustrés dans `examples/` ; les fichiers JSON doivent respecter la structure attendue par la commande correspondante.

## Utiliser L-math dans Python

```python
from lmath import solve, determinant, logistic_map

A = [[2.0, 1.0], [1.0, 3.0]]
b = [5.0, 6.0]

x = solve(A, b)
print("Solution :", x)
print("Déterminant :", determinant(A))

trajectory = logistic_map(x0=0.2, r=3.2, steps=10, discard=100)
print("Premières valeurs conservées :", trajectory[:5])
```

Les noms exportés et leurs rôles sont décrits dans [`docs/API_REFERENCE.md`](docs/API_REFERENCE.md). Les conventions mathématiques et les hypothèses sont précisées dans les documents spécialisés.

## Tests et qualité

Exécuter les tests :

```bash
python -m unittest discover -s tests -v
```

Les benchmarks sont des outils exploratoires, pas des garanties de performance :

```bash
python benchmarks/bench_solve.py
python benchmarks/bench_ode.py
python benchmarks/bench_statistics.py
```

Pour comparer des résultats, utilisez le même matériel, la même version de Python, les mêmes paramètres et plusieurs répétitions. Les temps d'un ordinateur ne prédisent pas ceux d'un téléphone.

## Structure du projet

```text
L-math/
├── assets/          # Illustration du projet
├── benchmarks/      # Mesures indicatives
├── docs/            # Fondements, API, architecture et publication
├── examples/        # Fichiers JSON exécutables
├── lmath/           # Bibliothèque Python et interface CLI
├── tests/           # Tests unitaires et contrats d'API
├── CHANGELOG.md     # Historique des versions
├── LICENSE          # Licence MIT
├── pyproject.toml   # Métadonnées et installation du paquet
└── README.md        # Guide utilisateur
```

## Précision et limites

- Les calculs reposent sur les flottants Python ; les erreurs d'arrondi sont possibles.
- Une petite erreur de résidu ne constitue pas une preuve universelle de bonne condition numérique.
- Les méthodes spectrales et itératives dépendent des hypothèses, de l'initialisation et des tolérances.
- Les solveurs d'EDO sont explicites et à pas fixe ; ils ne sont pas adaptés automatiquement aux problèmes raides.
- Les intervalles de confiance proposés reposent sur une approximation normale.
- L'optimisation implémentée cible les fonctions quadratiques et des contraintes de type boîte.
- La suite logistique et le Jeu de la vie sont des modèles pédagogiques avec les conventions décrites dans `docs/SIMULATION.md`.

Ne pas utiliser L-math seul pour des applications médicales, industrielles, financières, de sécurité ou toute décision critique exigeant un logiciel validé.

## Documentation et contribution

Commencez par :

- [`docs/MATHEMATICAL_FOUNDATIONS.md`](docs/MATHEMATICAL_FOUNDATIONS.md) — bases mathématiques ;
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — organisation du code ;
- [`docs/API_REFERENCE.md`](docs/API_REFERENCE.md) — fonctions publiques ;
- [`docs/SIMULATION.md`](docs/SIMULATION.md) — modèles dynamiques ;
- [`docs/ROADMAP.md`](docs/ROADMAP.md) — orientations du projet ;
- [`docs/RELEASING.md`](docs/RELEASING.md) — publier une version.

Les contributions sont les bienvenues : signalement de bugs, tests, documentation, exemples ou nouvelles méthodes. Avant une Pull Request :

1. Créez une branche dédiée.
2. Ajoutez un test reproductible pour tout changement de comportement.
3. Exécutez `python -m unittest discover -s tests -v`.
4. Expliquez les hypothèses mathématiques et les limites.
5. Décrivez clairement les changements dans la Pull Request.

## Licence

L-math est distribué sous licence MIT. Consultez [`LICENSE`](LICENSE).

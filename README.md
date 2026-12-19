<div align="center">
  <img src="assets/l-math-cover.png" alt="Illustration scientifique de L-math : courbes, matrices, vecteurs et surfaces numériques" width="100%">
  <h1>L-math</h1>
  <p><strong>Explore mathematics. Compute with care. Understand every result.</strong></p>
  <p>
    <img alt="Version 0.8.0" src="https://img.shields.io/badge/version-0.8.0-2563eb">
    <img alt="Python 3.8+" src="https://img.shields.io/badge/Python-3.8%2B-3776AB">
    <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-22c55e">
    <img alt="No runtime dependencies" src="https://img.shields.io/badge/runtime%20dependencies-none-8b5cf6">
  </p>
  <p><em>Un laboratoire léger et libre pour explorer les mathématiques numériques, les statistiques et l'optimisation.</em></p>
</div>

**L-math** est une bibliothèque Python open source qui rassemble des méthodes de mathématiques appliquées dans un seul outil simple à installer et à comprendre. Elle s'adresse aux étudiants, enseignants, autodidactes et développeurs qui veulent effectuer des calculs, tester des algorithmes et comprendre comment les résultats sont obtenus.

Pas besoin d'installer NumPy ou SciPy pour commencer : les fonctionnalités principales utilisent uniquement la bibliothèque standard de Python.

> **Nouveauté de la version 0.8.0 :** un module d'optimisation numérique avec descente de gradient, recherche linéaire d'Armijo et contraintes de type boîte, accompagné d'une commande terminal prête à l'emploi.

---

## Sommaire

- [Pourquoi utiliser L-math ?](#pourquoi-utiliser-l-math-)
- [Démarrer rapidement](#démarrer-rapidement)
- [Nouveauté 0.8.0 : optimisation](#nouveauté-080--optimisation-numérique)
- [Fonctionnalités](#fonctionnalités)
- [Exemples d'utilisation](#exemples-dutilisation)
- [Utiliser L-math depuis Python](#utiliser-l-math-depuis-python)
- [Installation détaillée](#installation-détaillée)
- [Tests et benchmarks](#tests-et-benchmarks)
- [Structure du projet](#structure-du-projet)
- [Limites connues](#limites-connues)
- [Contribuer](#contribuer)
- [Licence et feuille de route](#licence-et-feuille-de-route)

## Pourquoi utiliser L-math ?

| Ce que vous cherchez | Ce que propose L-math |
|---|---|
| Résoudre un problème mathématique | Des fonctions Python et des commandes terminal cohérentes |
| Comprendre une méthode numérique | Des fondements mathématiques et des explications dans `docs/` |
| Vérifier un résultat | Des tests unitaires et des calculs de résidus ou d'erreurs lorsque pertinent |
| Faire des expériences | Des exemples reproductibles et des scripts de benchmark |
| Travailler sur une machine modeste | Un cœur léger, sans dépendances scientifiques externes |

L-math privilégie la lisibilité et la pédagogie. Le code est conçu pour être étudié, modifié et étendu. Il ne cherche pas à remplacer les environnements spécialisés comme NumPy, SciPy, R, MATLAB ou un logiciel de calcul formel.

## Démarrer rapidement

### 1. Prérequis

- Python **3.8 ou supérieur**.
- Un terminal sous Linux, macOS, Windows ou Termux/Android.
- Aucun paquet Python externe requis pour les fonctionnalités incluses.

### 2. Obtenir le projet

Téléchargez l'archive ZIP de la release et extrayez-la, ou clonez votre dépôt :

```bash
git clone https://github.com/<VOTRE-COMPTE>/L-math.git
cd L-math
```

Remplacez `<VOTRE-COMPTE>` par le nom réel du compte ou de l'organisation qui héberge le dépôt. Si vous utilisez une archive, entrez dans le dossier extrait `L-math-v0.8.0`.

### 3. Vérifier et lancer

```bash
python --version
python -m lmath --version
python -m lmath --help
python -m lmath demo
```

Vous venez d'exécuter L-math. Il n'est pas nécessaire d'installer le projet avec `pip` pour utiliser les commandes depuis le dossier racine.

### 4. Exécuter les tests

```bash
python -m unittest discover -s tests -v
```

Cette commande vérifie les modules et les fonctionnalités livrées avec le projet.

## Nouveauté 0.8.0 : optimisation numérique

L'optimisation consiste à rechercher un point qui minimise une fonction objectif. Dans cette version, L-math propose une descente de gradient pour les fonctions quadratiques de la forme :

\[
 f(x)=\frac12 x^\mathsf{T}Qx+b^\mathsf{T}x+c,
\]

où `Q` est une matrice symétrique, `b` un vecteur et `c` un réel. Son gradient est :

\[
 \nabla f(x)=Qx+b.
\]

L'algorithme met à jour le point courant selon une direction opposée au gradient :

\[
 x_{k+1}=x_k-\alpha_k\nabla f(x_k).
\]

Lorsque la recherche linéaire est activée (par défaut), le pas \(\alpha_k\) est réduit jusqu'à satisfaire une condition de diminution d'Armijo. Des contraintes simples de type boîte, \(\ell_i\leq x_i\leq u_i\), peuvent également être fournies ; la projection maintient alors les itérés dans le domaine autorisé.

### Lancer le nouvel exemple

Un exemple est fourni dans `examples/quadratic_2d.json`. Il correspond à :

\[
 f(x,y)=x^2+2y^2-2x-8y+10,
\]

dont le minimum global est atteint en \((1,2)\), avec \(f(1,2)=1\).

Lancez :

```bash
python -m lmath minimize examples/quadratic_2d.json
```

La commande affiche le point calculé, la valeur de la fonction, la norme du gradient, le nombre d'itérations et l'indicateur de convergence.

Options disponibles :

```bash
python -m lmath minimize examples/quadratic_2d.json --tol 1e-10
python -m lmath minimize examples/quadratic_2d.json --max-iter 5000
python -m lmath minimize examples/quadratic_2d.json --learning-rate 0.5
python -m lmath minimize examples/quadratic_2d.json --no-line-search
```

Pour activer les contraintes boîte dans un fichier JSON, ajoutez par exemple :

```json
"bounds": {
  "lower": [0.0, 0.0],
  "upper": [0.5, 1.0]
}
```

Les bornes doivent avoir la même dimension que le vecteur initial `x0`.

## Fonctionnalités

| Domaine | Méthodes disponibles |
|---|---|
| Algèbre linéaire | Élimination de Gauss, factorisation LU avec pivotement, déterminant, résolution de systèmes |
| Méthodes spectrales | Méthode de la puissance, puissance inverse avec décalage, quotient de Rayleigh, résidu propre |
| Approximation | Interpolation de Lagrange et Newton, moindres carrés polynomiaux |
| Calcul numérique | Différences finies, rectangles, point milieu, trapèzes, Simpson |
| Équations différentielles | Euler explicite, Heun, Runge–Kutta classique d'ordre 4 |
| Probabilités et statistiques | Statistiques descriptives, loi normale, loi binomiale, loi de Poisson, intervalle de confiance normal |
| Simulation | Intégration Monte-Carlo avec graine reproductible |
| Optimisation | Descente de gradient, recherche Armijo, projection sur contraintes boîte, gradient numérique |

## Exemples d'utilisation

Toutes les commandes acceptent `--help` pour afficher leurs paramètres. Les fichiers d'exemple dans `examples/` montrent le format JSON attendu.

### Résoudre un système linéaire

```bash
python -m lmath solve examples/system_3x3.json --method lu
```

### Calculer un déterminant

```bash
python -m lmath determinant examples/matrix_3x3.json
```

### Approximer une valeur propre dominante

```bash
python -m lmath eigen examples/diagonal_3x3.json --method power
```

### Interpoler des données

```bash
python -m lmath interpolate examples/interpolation.json --method newton --at 1.5
```

### Ajuster un polynôme par moindres carrés

```bash
python -m lmath fit examples/measurements.json --degree 1
```

### Dériver et intégrer numériquement

```bash
python -m lmath differentiate examples/polynomial.json --at 2 --method central
python -m lmath integrate examples/polynomial.json --a 0 --b 2 --n 100 --method simpson
```

### Résoudre une équation différentielle

```bash
python -m lmath ode examples/ode_decay.json --method rk4 --steps 100
```

### Décrire un échantillon statistique

```bash
python -m lmath stats examples/sample_data.json --confidence 0.95
```

### Estimer une intégrale par Monte-Carlo

```bash
python -m lmath monte-carlo examples/monte_carlo_polynomial.json \
  --a 0 --b 1 --samples 50000 --seed 42
```

## Utiliser L-math depuis Python

Vous pouvez appeler directement les fonctions, sans passer par l'interface terminal.

### Optimisation d'une fonction quadratique

```python
from lmath import quadratic_value, quadratic_gradient, gradient_descent

Q = [[2.0, 0.0], [0.0, 4.0]]
b = [-2.0, -8.0]
c = 10.0

objective = lambda x: quadratic_value(Q, b, x, c)
gradient = lambda x: quadratic_gradient(Q, b, x)

result = gradient_descent(
    objective,
    gradient,
    x0=[8.0, -3.0],
    learning_rate=1.0,
    tol=1e-8,
    max_iter=10000,
)

print("Point trouvé :", result["x"])
print("Valeur minimale :", result["value"])
print("Convergence :", result["converged"])
```

Le dictionnaire résultat contient également `gradient_norm`, `iterations` et `history`, utile pour analyser l'évolution de l'algorithme.

### Gradient par différences finies

Si vous disposez d'une fonction mais pas de son gradient analytique :

```python
from lmath import numerical_gradient

f = lambda x: x[0] ** 2 + 3.0 * x[1] ** 2
print(numerical_gradient(f, [2.0, 1.0]))  # proche de [4, 6]
```

Les différences finies sont une approximation numérique : le choix du pas influence l'erreur d'arrondi et l'erreur de troncature.

## Installation détaillée

### Linux / Ubuntu

```bash
sudo apt update
sudo apt install python3 git

git clone https://github.com/<VOTRE-COMPTE>/L-math.git
cd L-math
python3 -m lmath --help
```

### Termux / Android

```bash
pkg update
pkg install python git

git clone https://github.com/<VOTRE-COMPTE>/L-math.git
cd L-math
python -m lmath --help
python -m unittest discover -s tests -v
```

L-math est volontairement léger pour les appareils modestes. Les temps de calcul dépendront néanmoins de la taille des matrices, du nombre d'échantillons et du matériel utilisé.

### Windows

Installez Python 3.8 ou supérieur, téléchargez et extrayez l'archive, puis ouvrez PowerShell dans le dossier du projet :

```powershell
py -m lmath --help
py -m unittest discover -s tests -v
```

## Tests et benchmarks

Exécuter tous les tests :

```bash
python -m unittest discover -s tests -v
```

Exécuter quelques benchmarks ciblés :

```bash
python benchmarks/bench_solve.py
python benchmarks/bench_ode.py
python benchmarks/bench_statistics.py
```

Les benchmarks sont indicatifs. Pour comparer deux méthodes, utilisez la même machine, la même version de Python, les mêmes données et plusieurs répétitions. Les résultats obtenus sur l'ordinateur de développement ne prédisent pas ceux d'un téléphone.

## Structure du projet

```text
L-math-v0.8.0/
├── assets/          # Illustration du projet
├── benchmarks/      # Scripts de mesure
├── docs/            # Fondements, architecture et notes mathématiques
├── examples/        # Jeux de données JSON prêts à l'emploi
├── lmath/           # Bibliothèque Python et interface CLI
├── tests/           # Tests unitaires
├── CHANGELOG.md     # Historique des versions
├── LICENSE          # Licence MIT
└── README.md        # Guide utilisateur
```

## Limites connues

- Les calculs utilisent les nombres flottants Python ; des erreurs d'arrondi sont donc possibles.
- La méthode d'optimisation proposée dans cette version cible les fonctions quadratiques différentiables. Elle ne constitue pas un solveur universel pour toutes les fonctions non convexes.
- La convergence de la descente de gradient dépend notamment de la fonction, de son conditionnement, du point initial et des critères d'arrêt. L'indicateur `converged` signale que le critère sur le gradient projeté a été atteint ; il ne certifie pas à lui seul un minimum global.
- Les contraintes implémentées sont des bornes par coordonnée, pas des contraintes générales d'égalité ou d'inégalité.
- Le module EDO reste un solveur explicite à pas fixe et ne traite pas automatiquement tous les problèmes raides.
- Les intervalles de confiance statistiques sont des approximations normales ; pour les petits échantillons, une méthode fondée sur la loi de Student peut être préférable.
- L-math est un projet pédagogique et expérimental, pas un logiciel certifié pour les applications critiques.

## Contribuer

Les contributions sont les bienvenues : signalement de bugs, amélioration de la documentation, nouveaux exemples, tests ou méthodes numériques.

1. Créez un fork du dépôt.
2. Créez une branche dédiée à votre modification.
3. Ajoutez ou adaptez les tests correspondants.
4. Exécutez `python -m unittest discover -s tests -v`.
5. Décrivez clairement le changement et les éventuelles limites numériques dans votre pull request.

Pour une nouvelle méthode mathématique, merci d'indiquer autant que possible les hypothèses, la formule utilisée, le domaine de validité et une référence ou une justification.

## Licence et feuille de route

L-math est distribué sous licence **MIT**. Consultez le fichier [`LICENSE`](LICENSE).

---

<div align="center">
  <strong>L-math — apprendre, expérimenter, vérifier.</strong><br>
  <sub>Si ce projet vous est utile, vous pouvez le partager, signaler un problème ou contribuer à son amélioration.</sub>
</div>

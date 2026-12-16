<div align="center">
  <img src="assets/mathlab-cover.png" alt="Visualisation scientifique de MathLab : courbe d'interpolation, points de données, matrice, vecteurs et surface numérique" width="100%" />
  <h1>L-math</h1>
  <p><strong>Explore mathematics. Build numerical methods. Verify every result.</strong></p>
  <p><em>Un laboratoire de calcul mathématique léger, pédagogique et open source.</em></p>
  <p>
    <img src="https://img.shields.io/badge/version-0.5.0-2563eb" alt="Version 0.5.0" />
    <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB" alt="Python 3.8 ou supérieur" />
    <img src="https://img.shields.io/badge/dependencies-none-16a34a" alt="Aucune dépendance externe" />
    <img src="https://img.shields.io/badge/license-MIT-64748b" alt="Licence MIT" />
  </p>
</div>

**L-math** est un petit environnement de calcul scientifique en ligne de commande. Il rassemble des méthodes de mathématiques appliquées dans un logiciel simple à installer, sans NumPy, SciPy ni dépendance Python externe.

Il s'adresse aux étudiants, enseignants, autodidactes et curieux qui souhaitent **résoudre des problèmes, expérimenter des algorithmes et comprendre les méthodes numériques** sans installer une pile scientifique volumineuse.

> **À savoir :** L-math est un projet pédagogique en développement. Il est utile pour apprendre et expérimenter, mais ne remplace pas les bibliothèques scientifiques éprouvées pour les calculs de production, critiques ou de très grande dimension.

## Sommaire

- [Pourquoi utiliser L-math ?](#pourquoi-utiliser-mathlab-)
- [Fonctionnalités](#fonctionnalités)
- [Installation](#installation)
- [Premiers calculs](#premiers-calculs)
- [Utiliser ses propres données](#utiliser-ses-propres-données)
- [Référence des commandes](#référence-des-commandes)
- [Précision et limites](#précision-et-limites)
- [Tests](#tests)
- [Documentation](#documentation)
- [Contribuer](#contribuer)
- [Licence](#licence)

## Pourquoi utiliser L-math ?

- **Simple :** Python 3.8+ suffit ; aucune bibliothèque externe à installer.
- **Léger :** conçu pour fonctionner sur Linux, Ubuntu et Termux, y compris sur Android ARM 32 bits.
- **Pédagogique :** les méthodes sont implémentées de façon lisible et accompagnées de leurs fondements mathématiques.
- **Vérifiable :** les fonctionnalités sont accompagnées de tests et d'exemples reproductibles.
- **Évolutif :** le projet s'enrichit progressivement, tout en conservant les modules précédents.

## Fonctionnalités

| Domaine | Ce que vous pouvez faire |
|---|---|
| Algèbre linéaire | Opérations matricielles, résolution de systèmes par Gauss |
| Factorisation LU | Factoriser une matrice, résoudre des systèmes et calculer un déterminant |
| Méthodes spectrales | Approcher la valeur propre dominante ou une valeur propre proche d'un décalage |
| Interpolation | Évaluer un interpolant par Lagrange ou Newton |
| Moindres carrés | Ajuster un polynôme aux données par factorisation QR |
| Dérivation numérique | Approximer les dérivées première et seconde par différences finies |
| Intégration numérique | Calculer une approximation par rectangles, point milieu, trapèzes ou Simpson |
| Équations différentielles | Euler explicite, Heun, Runge–Kutta classique RK4 |

## Installation

### Prérequis

- Python **3.8 ou supérieur**.
- Aucun paquet Python externe.
- Environnements ciblés : Ubuntu, Linux et Termux sur Android (ARM 32 bits inclus).

### Option A — Télécharger l'archive

Téléchargez l'archive de la version souhaitée depuis la section **Releases** du dépôt GitHub, extrayez-la, puis ouvrez un terminal dans le dossier `MathLab-v0.5.0`.

### Option B — Cloner le dépôt

```bash
git clone <URL_DU_DEPOT_GITHUB>
cd MathLab
```

Remplacez `<URL_DU_DEPOT_GITHUB>` par l'adresse GitHub du dépôt.

### Ubuntu / Linux

```bash
sudo apt update
sudo apt install python3
python3 --version
```

### Termux (Android)

```bash
pkg update
pkg install python git
python --version
```

MathLab n'a pas besoin d'être compilé et ne nécessite pas de connexion Internet après son installation.

## Premiers calculs

Toutes les commandes suivantes s'exécutent depuis le dossier racine du projet.

### 1. Afficher l'aide

```bash
python -m mathlab --help
python -m mathlab --version
```

### 2. Résoudre un système linéaire

```bash
python -m mathlab solve examples/system_3x3.json --method gauss
```

Pour utiliser la factorisation LU :

```bash
python -m mathlab solve examples/system_3x3.json --method lu
```

### 3. Calculer un déterminant

```bash
python -m mathlab determinant examples/matrix_3x3.json
```

### 4. Approcher une valeur propre

```bash
python -m mathlab eigen examples/diagonal_3x3.json --method power
```

### 5. Interpoler des données

```bash
python -m mathlab interpolate examples/interpolation.json --method newton --at 1.5
```

### 6. Ajuster une courbe par moindres carrés

```bash
python -m mathlab fit examples/measurements.json --degree 1 --at 2.5
```

### 7. Dériver un polynôme numériquement

L'exemple fourni représente `p(x) = 1 - 2x + x³`.

```bash
python -m mathlab differentiate examples/polynomial.json --at 2 --method central --step 0.0001
```

Pour calculer la dérivée seconde :

```bash
python -m mathlab differentiate examples/polynomial.json --at 2 --order 2 --step 0.001
```

### 8. Intégrer un polynôme

Calculer l'intégrale sur `[0, 2]` par Simpson :

```bash
python -m mathlab integrate examples/polynomial.json --a 0 --b 2 --n 100 --method simpson
```

Comparer avec la méthode des trapèzes :

```bash
python -m mathlab integrate examples/polynomial.json --a 0 --b 2 --n 100 --method trapezoid
```
### 9. Résoudre une équation différentielle

Le module EDO traite le problème scalaire

\[
y'=f(t,y),\qquad y(t_0)=y_0.
\]

Les méthodes ont les ordres globaux théoriques suivants, sous les hypothèses usuelles de régularité :

| Méthode | Ordre global | Caractéristique |
|---|---:|---|
| Euler explicite | 1 | Simple, mais moins précis à pas égal |
| Heun | 2 | Moyenne une pente initiale et une pente prédite |
| RK4 | 4 | Bonne précision pour de nombreux problèmes non raides |

### Utilisation depuis Python

```python
from mathlab import solve_ivp

# y' = -y, y(0) = 1
rhs = lambda t, y: -y
times, values = solve_ivp(
    rhs,
    t0=0.0,
    y0=1.0,
    t_end=1.0,
    steps=100,
    method="rk4",
)

print("Approximation de y(1) :", values[-1])
```

`solve_ivp` renvoie deux listes de même longueur : les instants et les valeurs calculées. Les méthodes acceptées sont `euler`, `heun` et `rk4`. L'intégration dans le sens inverse du temps est possible en choisissant `t_end < t0`.

### Format d'un problème EDO pour la CLI

Le fichier `examples/ode_decay.json` utilise le modèle linéaire homogène `y' = rate*y` :

```json
{
  "equation": "linear_homogeneous",
  "rate": -1.0,
  "t0": 0.0,
  "y0": 1.0,
  "t_end": 1.0,
  "exact": 0.36787944117144233
}
```

La commande CLI de cette version prend en charge ce modèle pédagogique précis. Pour toute fonction `f(t,y)` plus générale, utilisez l'API Python `solve_ivp`.

## Utiliser ses propres données

Les fichiers d'entrée sont au format JSON. Pour la dérivation et l'intégration, créez par exemple `mon_polynome.json` :

```json
{
  "description": "p(x) = 2 - 3x + 4x^2",
  "coefficients": [2, -3, 4]
}
```

Les coefficients sont rangés par puissances croissantes : `[c0, c1, c2]` représente `c0 + c1*x + c2*x²`.

Utilisez ensuite ce fichier dans les commandes :

```bash
python -m mathlab differentiate mon_polynome.json --at 1 --method central
python -m mathlab integrate mon_polynome.json --a 0 --b 3 --n 100 --method simpson
```

Pour les autres modules, consultez les exemples présents dans `examples/` : systèmes linéaires, matrices, valeurs propres, interpolation et mesures.

## Référence des commandes

| Commande | Rôle | Paramètres principaux |
|---|---|---|
| `solve` | Résoudre `Ax=b` | `--method gauss\|lu` |
| `lu` | Afficher `PA=LU` | fichier contenant `A` |
| `determinant` | Calculer `det(A)` | fichier contenant `A` |
| `eigen` | Approximer une valeur propre | `--method`, `--shift`, `--tol`, `--max-iter` |
| `interpolate` | Évaluer l'interpolant | `--method lagrange\|newton`, `--at` |
| `fit` | Ajuster un polynôme | `--degree`, `--at` |
| `differentiate` | Dériver numériquement | `--at`, `--step`, `--method`, `--order` |
| `integrate` | Intégrer numériquement | `--a`, `--b`, `--n`, `--method` |

Méthodes de dérivation : `forward`, `backward`, `central`. Méthodes d'intégration : `left`, `right`, `midpoint`, `trapezoid`, `simpson`.

## Précision et limites

Les calculs reposent sur les nombres flottants Python (`float`, généralement en double précision). Quelques précautions :

- Un pas `h` trop grand augmente l'erreur de troncature ; un pas trop petit peut amplifier les erreurs d'arrondi.
- Les formules centrées sont généralement plus précises que les formules progressives ou rétrogrades, à pas comparable et loin des problèmes de régularité.
- Simpson exige un nombre **pair** de sous-intervalles.
- Les méthodes composites supposent que la fonction est suffisamment régulière sur l'intervalle pour atteindre leurs ordres de convergence théoriques.
- Les algorithmes sont conçus pour l'apprentissage et les problèmes de taille modeste. Vérifiez les résultats sur les cas sensibles ou mal conditionnés.

La CLI accepte volontairement des **coefficients polynomiaux** pour ces nouveaux calculs : elle n'exécute pas de fonction Python arbitraire fournie dans un JSON.

### Premier essai

```bash
python --version
python -m mathlab --version
python -m mathlab demo
```

### Résoudre une EDO en une commande

L'exemple fourni correspond à la décroissance exponentielle :

\[
y'(t)=-y(t),\qquad y(0)=1,\qquad y(1)=e^{-1}.
\]

```bash
python -m mathlab ode examples/ode_decay.json --method rk4 --steps 10
```

Comparer les trois méthodes :

```bash
python -m mathlab ode examples/ode_decay.json --method euler --steps 10
python -m mathlab ode examples/ode_decay.json --method heun  --steps 10
python -m mathlab ode examples/ode_decay.json --method rk4   --steps 10
```

La sortie affiche l'approximation finale, la valeur exacte de référence si elle est fournie dans le fichier JSON, l'erreur absolue et quelques points de la trajectoire.

## Tests

Depuis la racine du projet :

```bash
python -m unittest discover -s tests -v
```

Pour lancer les benchmarks :

```bash
python benchmarks/bench_methods.py
python benchmarks/bench_spectral.py
python benchmarks/bench_approximation.py
python benchmarks/bench_numerical.py
python benchmarks/bench_ode.py
```

Les temps dépendent du matériel et de la version de Python. Les benchmarks sont indicatifs : comparez les méthodes sur la même machine, dans des conditions similaires.

## Documentation

- `docs/MATHEMATICAL_FOUNDATIONS.md` — algèbre linéaire et méthodes spectrales.
- `docs/APPROXIMATION.md` — interpolation et moindres carrés.
- `docs/NUMERICAL_CALCULUS.md` — dérivation, quadrature et ordres d'erreur.
- `docs/ARCHITECTURE.md` — organisation technique du projet.
- `docs/ROADMAP.md` — prochaines étapes.

## Contribuer

Les contributions sont les bienvenues : signalement d'un bug, proposition d'exemple, amélioration de documentation, test supplémentaire ou nouvelle méthode numérique.

1. Décrivez le problème ou le besoin rencontré.
2. Expliquez la méthode mathématique envisagée et ses hypothèses.
3. Ajoutez des tests reproductibles.
4. Exécutez la suite complète avant de proposer votre modification.

Pour signaler un problème, ouvrez une *Issue* dans le dépôt GitHub du projet.

## Licence

L-math est distribué sous licence **MIT**. Consultez le fichier [`LICENSE`](LICENSE).

---

<div align="center">
  <strong>L-math — comprendre les mathématiques, construire les méthodes, vérifier les résultats.</strong>
  <br />Made for learners, educators and curious minds.
</div>

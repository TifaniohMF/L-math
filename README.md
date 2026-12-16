<div align="center">
  <img src="assets/mathlab-cover.png" alt="Illustration scientifique de MathLab" width="100%">
  <h1>MathLab</h1>
  <p><strong>Explore mathematics. Build numerical methods. Verify every result.</strong></p>
  <p>
    <img alt="Version" src="https://img.shields.io/badge/version-0.6.0-2563eb">
    <img alt="Python" src="https://img.shields.io/badge/Python-3.8%2B-3776AB">
    <img alt="License" src="https://img.shields.io/badge/license-MIT-22c55e">
    <img alt="Dependencies" src="https://img.shields.io/badge/dependencies-none-8b5cf6">
  </p>
</div>

**MathLab** est un laboratoire open source de calcul mathématique écrit en Python. Il rassemble des méthodes de calcul numérique dans un outil léger, documenté et vérifiable. Il s'adresse aux étudiants, enseignants, autodidactes et développeurs qui souhaitent expérimenter les mathématiques appliquées sans installer une pile scientifique volumineuse.

> Cette version ajoute la résolution numérique des équations différentielles ordinaires (EDO), avec Euler explicite, Heun et Runge–Kutta d'ordre 4.

## À quoi sert MathLab ?

- Résoudre des systèmes linéaires et étudier les matrices.
- Approcher des valeurs propres et vecteurs propres.
- Interpoler des données et ajuster des polynômes.
- Calculer des dérivées et intégrales numériques.
- Résoudre des problèmes à valeur initiale pour des EDO scalaires.
- Comparer les méthodes à l'aide de tests et de petits benchmarks.

## Démarrage rapide

### Prérequis

- Python 3.8 ou plus récent.
- Aucun paquet Python externe requis pour les fonctionnalités du cœur.
- Linux, macOS, Windows ou Termux (Android) avec Python.

### Installation

Clonez le dépôt :

```bash
git clone https://github.com/VOTRE-PSEUDO/MathLab.git
cd MathLab
```

Ou téléchargez l'archive ZIP de la version souhaitée et extrayez-la. MathLab n'exige pas d'installation par `pip` : les commandes ci-dessous s'exécutent depuis le dossier du projet.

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

## Fonctionnalités

| Domaine | Méthodes disponibles |
|---|---|
| Algèbre linéaire | Élimination de Gauss, LU avec pivotement, déterminant |
| Calcul spectral | Méthode de la puissance, puissance inverse avec décalage |
| Approximation | Interpolation de Lagrange et Newton, moindres carrés |
| Calcul numérique | Différences finies, rectangles, point milieu, trapèzes, Simpson |
| Équations différentielles | Euler explicite, Heun, Runge–Kutta classique RK4 |

## Résoudre une équation différentielle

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

## Autres commandes

```bash
# Système linéaire
python -m mathlab solve examples/system_3x3.json --method lu

# Valeur propre dominante
python -m mathlab eigen examples/diagonal_3x3.json --method power

# Interpolation de Newton
python -m mathlab interpolate examples/interpolation.json --method newton --at 1.5

# Ajustement polynomial
python -m mathlab fit examples/measurements.json --degree 1

# Dérivation numérique
python -m mathlab differentiate examples/polynomial.json --at 2 --method central

# Intégration de Simpson (n doit être pair)
python -m mathlab integrate examples/polynomial.json --a 0 --b 2 --n 100 --method simpson
```

L'aide intégrée liste les options disponibles :

```bash
python -m mathlab --help
python -m mathlab ode --help
```

## Vérifier le projet

Depuis la racine du dépôt :

```bash
python -m unittest discover -s tests -v
```

Lancer les benchmarks indicatifs :

```bash
python benchmarks/bench_ode.py
python benchmarks/bench_numerical.py
```

Les temps dépendent fortement du processeur, de la version de Python et de la charge du système. Les benchmarks servent à comparer des méthodes sur une même machine ; ils ne constituent pas des garanties de performance.

## Structure du dépôt

```text
MathLab/
├── assets/          # Illustration du projet
├── benchmarks/      # Scripts de comparaison
├── docs/            # Fondements mathématiques et architecture
├── examples/        # Données d'exemple prêtes à l'emploi
├── mathlab/         # Bibliothèque et interface en ligne de commande
├── tests/           # Tests unitaires
├── LICENSE
└── README.md
```

## Limites connues

- Le solveur EDO actuel est scalaire et utilise un pas fixe.
- Euler, Heun et RK4 sont des méthodes explicites : elles peuvent être instables pour certains problèmes raides ou avec un pas trop grand.
- La CLI EDO expose pour l'instant le modèle `y' = rate*y`; l'API Python accepte des fonctions `f(t,y)` générales.
- MathLab est un projet pédagogique et expérimental ; les résultats numériques doivent être contrôlés selon le problème traité.

## Contribuer

Les contributions sont les bienvenues : signalement de bugs, cas de test, exemples, documentation et nouvelles méthodes. Pour proposer une modification :

1. Ouvrez une issue décrivant le problème ou l'idée.
2. Créez une branche dédiée.
3. Ajoutez des tests pour tout changement de comportement.
4. Vérifiez que `python -m unittest discover -s tests -v` passe.
5. Ouvrez une pull request avec une description claire et un exemple d'utilisation.

## Licence

MathLab est distribué sous licence MIT. Consultez [`LICENSE`](LICENSE).

---

<div align="center">
  <strong>MathLab — Learn the method. Test the result. Understand the mathematics.</strong>
</div>

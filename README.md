<div align="center">
  <img src="assets/mathlab-cover.png" alt="Illustration scientifique MathLab : interpolation, matrices, vecteurs et surfaces numériques" width="100%" />
  <h1>MathLab</h1>
  <p><strong>Un laboratoire numérique pour explorer, comprendre et expérimenter les mathématiques.</strong></p>
  <p>
    <img src="https://img.shields.io/badge/version-0.4.0-2563eb" alt="Version 0.4.0" />
    <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB" alt="Python 3.8+" />
    <img src="https://img.shields.io/badge/dependencies-zero-16a34a" alt="Sans dépendance externe" />
    <img src="https://img.shields.io/badge/license-MIT-64748b" alt="Licence MIT" />
  </p>
</div>

**MathLab** est un projet open source de calcul scientifique construit progressivement autour d'une idée : relier les fondements mathématiques, les algorithmes numériques et leur validation expérimentale. Il privilégie une implémentation Python lisible, des tests reproductibles et une architecture légère, adaptée aussi bien à un ordinateur modeste qu'à **Termux sur Android ARM 32 bits**.

> Le projet est pédagogique et expérimental. Il ne prétend pas remplacer les bibliothèques scientifiques industrielles ni garantir une précision arbitraire sur des problèmes mal conditionnés.

## Sommaire

- [Vision](#-vision)
- [Fonctionnalités](#-fonctionnalités)
- [Installation](#-installation)
- [Démarrage rapide](#-démarrage-rapide)
- [Exemples](#-exemples)
- [Organisation du dépôt](#-organisation-du-dépôt)
- [Tests et benchmarks](#-tests-et-benchmarks)
- [Principes numériques](#-principes-numériques)
- [Feuille de route](#-feuille-de-route)
- [Contribution](#-contribution)
- [Licence](#-licence)

## 🎯 Vision

MathLab suit une démarche scientifique et progressive :

1. **Formuler** le problème et les hypothèses mathématiques.
2. **Démontrer** les propriétés utiles de la méthode.
3. **Implémenter** un algorithme simple et explicable.
4. **Vérifier** les résultats par des tests et des cas limites.
5. **Mesurer** les performances et les erreurs numériques.
6. **Documenter** les choix, limites et résultats.

Python constitue l'implémentation de référence. Des noyaux C ou C++ ne seront envisagés que lorsqu'un benchmark reproductible montrera un besoin réel.

## 🧮 Fonctionnalités

| Domaine | Fonctionnalités |
|---|---|
| Algèbre linéaire | Opérations matricielles, produit matrice-vecteur, Gauss avec pivotement partiel |
| Factorisation | LU avec pivotement partiel, résolution réutilisable, déterminant |
| Calcul spectral | Puissance, puissance inverse avec décalage, quotient de Rayleigh, résidu propre |
| Interpolation | Lagrange, différences divisées et évaluation de Newton |
| Approximation | Ajustement polynomial par moindres carrés avec QR (Gram-Schmidt modifié) |
| Qualité | Tests unitaires, exemples JSON, mesures de résidus, scripts de benchmark |

### Nouveautés de la version 0.4.0

- Interpolation de Lagrange et de Newton.
- Construction des différences divisées.
- Ajustement polynomial par moindres carrés avec factorisation QR.
- Évaluation polynomiale par le schéma de Horner.
- Commandes terminal dédiées et nouveaux exemples.
- Documentation mathématique et couverture illustrée du projet.

## ⚙️ Installation

### Prérequis

- Python 3.8 ou supérieur.
- Aucun paquet Python externe nécessaire.
- Environnements visés : Linux/Ubuntu et Termux Android (y compris ARM 32 bits).

### Ubuntu / Linux

```bash
git clone <URL_DU_DEPOT>
cd MathLab
python3 -m unittest discover -s tests -v
```

### Termux (Android ARM 32 bits inclus)

```bash
pkg update
pkg install python git
# Si tu utilises l'archive ZIP, extrais-la puis entre dans le dossier MathLab-v0.4.0.
cd MathLab-v0.4.0
python -m unittest discover -s tests -v
```

Aucune compilation native ni installation de NumPy/SciPy n'est requise.

## 🚀 Démarrage rapide

Depuis la racine du dépôt :

```bash
# Afficher la version et l'aide
python -m mathlab --version
python -m mathlab --help

# Résoudre un système linéaire avec Gauss ou LU
python -m mathlab solve examples/system_3x3.json --method gauss
python -m mathlab solve examples/system_3x3.json --method lu

# Calculer un déterminant
python -m mathlab determinant examples/matrix_3x3.json

# Approximer une valeur propre dominante
python -m mathlab eigen examples/diagonal_3x3.json --method power

# Interpoler les données à x = 1.5
python -m mathlab interpolate examples/interpolation.json --method lagrange --at 1.5
python -m mathlab interpolate examples/interpolation.json --method newton --at 1.5

# Ajuster un polynôme de degré 1 aux mesures
python -m mathlab fit examples/measurements.json --degree 1 --at 2.5
```

## 📚 Exemples

### Interpolation

Le fichier `examples/interpolation.json` contient :

```json
{
  "x": [0, 1, 2],
  "y": [1, 3, 9]
}
```

Les deux interpolants donnent ici le même polynôme :

\[
P(x)=1+2x^2,\qquad P(1.5)=5.5.
\]

### Moindres carrés

`examples/measurements.json` fournit des mesures légèrement bruitées. Pour ajuster une droite :

```bash
python -m mathlab fit examples/measurements.json --degree 1
```

La sortie présente les coefficients dans l'ordre des puissances croissantes, puis la norme euclidienne du résidu. La commande accepte aussi `--at VALEUR` pour évaluer le polynôme ajusté.

### Format des données

Les commandes d'interpolation et d'ajustement attendent un objet JSON contenant deux tableaux de même longueur, `x` et `y`. Les abscisses doivent être distinctes pour l'interpolation. L'ajustement exige au moins `degree + 1` observations et une matrice de conception de rang complet.

## 🗂️ Organisation du dépôt

```text
MathLab-v0.4.0/
├── assets/                 # Illustration du projet
├── benchmarks/             # Mesures de performance
├── docs/                   # Fondements mathématiques et architecture
├── examples/               # Jeux de données JSON
├── mathlab/
│   ├── approximation.py    # Lagrange, Newton, moindres carrés
│   ├── linalg.py           # Algèbre linéaire et LU
│   ├── spectral.py         # Méthodes spectrales
│   ├── cli.py              # Interface en ligne de commande
│   └── ...
└── tests/                  # Tests unitaires
```

## 🧪 Tests et benchmarks

Exécuter toute la suite :

```bash
python -m unittest discover -s tests -v
```

Lancer les benchmarks :

```bash
python benchmarks/bench_methods.py
python benchmarks/bench_spectral.py
python benchmarks/bench_approximation.py
```

Les benchmarks dépendent du matériel, de la version de Python et de la charge du système. Compare les résultats sur la même machine et dans les mêmes conditions ; ne transpose pas directement des temps obtenus sur un ordinateur vers un téléphone.

## 🔬 Principes numériques

- Les calculs utilisent les flottants Python (`float`, généralement IEEE 754 double précision).
- Les résidus servent à évaluer la qualité d'une solution, mais ne remplacent pas une analyse du conditionnement.
- L'ajustement polynomial utilise QR plutôt que les équations normales afin d'éviter d'aggraver inutilement le conditionnement.
- Les polynômes de degré élevé peuvent présenter des oscillations et une forte sensibilité aux données. Il faut choisir le degré avec discernement.
- Les algorithmes actuels privilégient la clarté et l'apprentissage ; les limites numériques sont documentées dans `docs/`.

Pour approfondir : [docs/APPROXIMATION.md](docs/APPROXIMATION.md), [docs/MATHEMATICAL_FOUNDATIONS.md](docs/MATHEMATICAL_FOUNDATIONS.md) et [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## 🧭 Feuille de route

| Version | Axe | État |
|---|---|---|
| 0.1.x | Fondations et élimination de Gauss | Réalisé |
| 0.2.x | Factorisation LU | Réalisé |
| 0.3.x | Méthodes spectrales | Réalisé |
| 0.4.0 | Interpolation et moindres carrés | Version actuelle |
| 0.5.x | Dérivation numérique et quadrature | À construire |
| 0.6.x | Équations différentielles ordinaires | À construire |
| 0.7.x | Probabilités et statistiques | À construire |
| 0.8.x | Optimisation numérique | À construire |
| 1.0.0 | API stabilisée et validation élargie | Objectif |
| 2.x | Extensions natives C/C++ si justifiées | Long terme |

## 🤝 Contribution

Les contributions pédagogiques et techniques sont bienvenues : correction d'une preuve, nouveau cas de test, exemple, documentation ou amélioration mesurée. Avant toute proposition, exécuter les tests et décrire le problème traité, la méthode choisie et les limites connues.

## 📄 Licence

MathLab est distribué sous licence MIT. Voir le fichier [LICENSE](LICENSE).

---

<div align="center">
  <strong>MathLab — comprendre les mathématiques, construire les méthodes, vérifier les résultats.</strong>
</div>

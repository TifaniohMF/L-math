# MathLab

**Laboratoire open source de calcul mathématique et scientifique.**

MathLab est un projet expérimental multidisciplinaire qui vise à construire progressivement une bibliothèque de calcul scientifique, en commençant par des algorithmes transparents en Python, puis en introduisant des noyaux C et C++ lorsque les mesures justifieront leur utilisation.

## Version actuelle

`0.1.0` — algèbre linéaire fondamentale.

Fonctionnalités :
- vecteurs et matrices à partir de listes Python ;
- opérations matricielles de base ;
- résolution de systèmes carrés par élimination de Gauss avec pivot partiel ;
- calcul du résidu ;
- interface en ligne de commande ;
- tests automatisés sans dépendance externe ;
- benchmark reproductible simple.

> MathLab est un projet pédagogique et expérimental. Il ne remplace pas une bibliothèque numérique validée pour les calculs critiques.

## Compatibilité

- Python 3.8+ (code volontairement conservateur)
- Linux, Ubuntu et Termux
- ARM 32 bits : aucune dépendance compilée requise pour la version initiale
- Bibliothèque standard Python uniquement

## Installation

```bash
python --version
git clone https://github.com/TON-PSEUDO/MathLab.git
cd MathLab
python -m unittest discover -s tests -v
```

Aucune installation de paquet externe n'est nécessaire.

## Démonstration rapide

```bash
python -m mathlab solve examples/system_2x2.json
python -m mathlab demo
```

Pour utiliser le module depuis un autre script :

```python
from mathlab.linalg import solve

A = [[2.0, 1.0], [1.0, 3.0]]
b = [5.0, 7.0]
x = solve(A, b)
print(x)  # [1.6, 1.8]
```

## Structure

```text
MathLab/
├── mathlab/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── linalg.py
│   └── errors.py
├── tests/
│   └── test_linalg.py
├── examples/
│   └── system_2x2.json
├── benchmarks/
│   └── bench_solve.py
├── docs/
│   ├── MATHEMATICAL_FOUNDATIONS.md
│   ├── ARCHITECTURE.md
│   └── ROADMAP.md
├── .gitignore
├── LICENSE
└── README.md
```

## Méthode numérique v0.1

Pour résoudre \(Ax=b\), MathLab applique l'élimination de Gauss avec pivot partiel.

À chaque colonne \(k\), on choisit une ligne \(p\geq k\) maximisant \(|a_{pk}|\), puis on échange les lignes si nécessaire. On élimine ensuite les coefficients sous le pivot, puis on effectue une substitution arrière.

Le pivot partiel améliore la robustesse par rapport à une élimination sans permutation, mais ne garantit pas à lui seul une solution précise pour les matrices mal conditionnées.

Complexité :
- temps : \(O(n^3)\) ;
- mémoire de travail : \(O(n^2)\).

## Tests et benchmark

```bash
python -m unittest discover -s tests -v
python benchmarks/bench_solve.py
```

Le benchmark est indicatif : comparer des temps n'a de sens qu'à environnement, version Python, taille et nombre de répétitions identiques.

## Principes de contribution

1. Toute fonctionnalité doit avoir des tests.
2. Toute méthode numérique doit être expliquée mathématiquement.
3. Les erreurs et limites doivent être documentées.
4. Les optimisations doivent être accompagnées de benchmarks.
5. Les résultats doivent être reproductibles.

## Licence

MIT — voir `LICENSE`.

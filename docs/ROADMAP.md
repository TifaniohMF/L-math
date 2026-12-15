# Feuille de route MathLab

| Version | Objectif | État |
|---|---|---|
| 0.1.0 | Fondations, matrices et élimination de Gauss | Terminé |
| 0.2.0 | Factorisation LU avec pivotement partiel | Terminé |
| 0.3.0 | Méthodes de la puissance et puissance inverse | Terminé |
| 0.4.0 | Interpolation de Lagrange/Newton et moindres carrés QR | Terminé |
| 0.5.x | Dérivation numérique et quadrature | À venir |
| 0.6.x | EDO : Euler et Runge-Kutta | À venir |
| 0.7.x | Probabilités, statistiques et Monte-Carlo | À venir |
| 0.8.x | Optimisation numérique | À venir |
| 1.0.0 | Stabilisation de l'API, documentation et validation | Objectif |
| 2.x | Extensions C/C++ guidées par les benchmarks | Long terme |

## Principes de développement

Chaque nouvelle version doit conserver les tests des versions précédentes, documenter les hypothèses mathématiques, ajouter des tests de cas limites et rester utilisable sans dépendances scientifiques lourdes. Une optimisation native ne sera retenue que si un profilage reproductible la justifie.

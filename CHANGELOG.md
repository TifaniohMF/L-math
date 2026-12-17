# Changelog

## [0.7.0] - 2026-12-17

### Added
- Statistiques descriptives : effectif, moyenne, médiane, minimum, maximum, variance et écart-type empiriques.
- Densité et fonction de répartition de la loi normale.
- Fonctions de masse des lois binomiale et de Poisson.
- Intervalle de confiance normal bilatéral pour une moyenne.
- Estimation d'intégrale par Monte-Carlo avec graine reproductible et erreur-type estimée.
- Commandes CLI `stats` et `monte-carlo`.
- Guide utilisateur README réécrit, exemples, tests et benchmark dédiés.

### Changed
- Renommage du projet **MathLab** en **L-math**.
- Renommage du package Python `mathlab` en `lmath`.
- La commande devient `python -m lmath` et les imports `from lmath import ...`.

### Compatibility
- Les fonctionnalités mathématiques des versions précédentes sont conservées.
- Le changement du nom du package constitue une rupture de compatibilité pour les imports et commandes historiques.

## [0.6.0]
- Résolution numérique d'EDO : Euler explicite, Heun et Runge–Kutta classique d'ordre 4.

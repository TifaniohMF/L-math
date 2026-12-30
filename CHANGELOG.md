# Changelog

## [1.0.0] - 2026-12-30

### Stable release
- Première version stable de L-math après les versions expérimentales 0.x.
- Stabilisation de la version publique `lmath.__version__`.
- Ajout des métadonnées de paquet dans `pyproject.toml`.
- Ajout de la commande installable `lmath` via le point d'entrée console.
- Ajout d'une référence de l'API publique dans `docs/API_REFERENCE.md`.
- Ajout d'une procédure de release Git/GitHub CLI dans `docs/RELEASING.md`.
- Ajout de tests de contrat pour l'API publique et le point d'entrée CLI.
- Conservation des fonctionnalités de la v0.9.0 sans changement volontaire de leurs signatures.

### Compatibility
- Python 3.8 ou supérieur.
- Aucune dépendance d'exécution externe.
- Le lancement `python -m lmath` reste disponible.

## [0.9.0] - 2026-12-26

### Added
- Module `lmath.simulation` pour les systèmes dynamiques discrets.
- Suite logistique, estimation numérique de l'exposant de Lyapunov et automate cellulaire de Conway.
- Commandes CLI `logistic` et `life`.
- Exemples JSON, tests et documentation de simulation.

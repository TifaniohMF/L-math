# Journal des modifications

## [0.6.0] — 2026-12-16

### Ajouté
- Solveur EDO scalaire à pas fixe via `solve_ivp`.
- Méthodes Euler explicite, Heun et Runge–Kutta classique d'ordre 4.
- Intégration en temps direct ou rétrograde.
- Commande CLI `ode` pour le modèle pédagogique `y' = rate*y`.
- Exemple de décroissance exponentielle, tests, benchmark et documentation EDO.
- README réorienté vers les visiteurs et utilisateurs du dépôt.

### Compatibilité
- Les modules et commandes des versions antérieures sont conservés.
- Le cœur reste sans dépendance Python externe.

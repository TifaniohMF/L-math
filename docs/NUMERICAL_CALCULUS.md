# Calcul différentiel et intégral numérique

## Dérivation

Pour un pas `h > 0`, les approximations de la dérivée première sont :

- progressive : `f'(x) ≈ (f(x+h)-f(x))/h`, erreur de troncature en `O(h)` ;
- rétrograde : `f'(x) ≈ (f(x)-f(x-h))/h`, erreur en `O(h)` ;
- centrée : `f'(x) ≈ (f(x+h)-f(x-h))/(2h)`, erreur en `O(h²)`.

La dérivée seconde centrée est

`f''(x) ≈ (f(x+h)-2f(x)+f(x-h))/h²`, avec une erreur en `O(h²)` si la fonction est suffisamment régulière.

Diminuer `h` n'améliore pas indéfiniment le résultat : les erreurs d'arrondi et la soustraction de nombres proches finissent par dominer.

## Quadrature composite

Sur `[a,b]`, on partage l'intervalle en `n` sous-intervalles de largeur `h=(b-a)/n`.

- rectangles à gauche/droite : ordre global `O(h)` ;
- point milieu et trapèzes : ordre global `O(h²)` ;
- Simpson composite : ordre global `O(h⁴)` pour une fonction suffisamment régulière, avec `n` pair.

Simpson combine les valeurs aux extrémités, aux nœuds impairs avec poids 4 et aux nœuds pairs intérieurs avec poids 2.

## Domaine de la version

La CLI prend en entrée un polynôme réel décrit par ses coefficients en puissances croissantes. Cette restriction rend l'entrée reproductible et évite d'exécuter du code arbitraire fourni dans un fichier. Le module Python expose `differentiate`, `integrate` et `polynomial_value`.

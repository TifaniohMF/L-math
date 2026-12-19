# Optimisation numérique — L-math v0.8.0

## Modèle traité

La commande `minimize` traite une fonction quadratique

\[
f(x)=\tfrac12 x^TQx+b^Tx+c,
\]

avec `Q` symétrique. Son gradient vaut `Qx+b`. Le cas convexe strict est notamment garanti si `Q` est définie positive, mais le programme ne vérifie pas automatiquement cette propriété.

## Descente de gradient

À chaque itération, le programme calcule le gradient et construit un candidat dans la direction opposée. La recherche linéaire d'Armijo réduit le pas tant que la diminution suffisante n'est pas observée. La tolérance porte sur la norme du gradient (ou du gradient projeté lorsque des bornes sont actives).

## Contraintes boîte

Les contraintes `lower[i] <= x[i] <= upper[i]` sont traitées par projection coordonnée. Cette méthode ne couvre pas les contraintes générales telles que `Ax=b` ou `g(x)<=0`.

## Exemple JSON

```json
{
  "objective": "quadratic",
  "Q": [[2, 0], [0, 4]],
  "b": [-2, -8],
  "c": 10,
  "x0": [8, -3]
}
```

Exécution :

```bash
python -m lmath minimize examples/quadratic_2d.json
```

## API Python

- `quadratic_value(Q, b, x, c=0.0)` : évalue l'objectif.
- `quadratic_gradient(Q, b, x)` : calcule le gradient exact du modèle.
- `numerical_gradient(function, x, step=1e-6)` : approxime un gradient par différences centrées.
- `gradient_descent(function, gradient, x0, ...)` : exécute la descente et retourne un dictionnaire de résultats.

## Précautions

La convergence dépend de la fonction et du choix des paramètres. La recherche d'Armijo améliore le choix du pas, mais ne garantit pas un minimum global pour une fonction non convexe. Toujours examiner `converged`, la valeur finale, la norme du gradient et, si possible, comparer avec une solution analytique connue.

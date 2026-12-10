# Fondements mathématiques — v0.2.0

## 1. Factorisation avec pivotement

On construit une permutation `P`, une matrice triangulaire inférieure unitaire `L` et une matrice triangulaire supérieure `U` telles que

\[
PA=LU.
\]

À l'étape `k`, le pivot partiel choisit

\[
p=\operatorname*{arg\,max}_{i=k,\ldots,n-1}|u_{ik}|.
\]

On échange les lignes `k` et `p` de `U`, les indices correspondants de la permutation, ainsi que les coefficients déjà calculés dans les colonnes précédentes de `L`.

Pour chaque ligne `i>k`, le multiplicateur est

\[
\ell_{ik}=u_{ik}/u_{kk}.
\]

On effectue `U[i,:] <- U[i,:] - ell_ik U[k,:]` et on stocke `ell_ik` dans `L[i,k]`.

## 2. Convention de permutation

`permutation[i]` est l'indice de la ligne originale placée à la ligne courante `i`. Donc `(Pb)[i] = b[permutation[i]]` et `PA=LU`.

## 3. Résolution

À partir de `PA=LU`, on a `LUx=Pb`. On résout successivement

\[
Ly=Pb,\qquad Ux=y.
\]

La factorisation coûte `O(n^3)`, puis chaque nouveau second membre coûte `O(n^2)`. C'est avantageux quand plusieurs vecteurs `b` partagent la même matrice `A`.

## 4. Déterminant

Puisque `det(L)=1`, `det(P) det(A)=det(U)`. Ainsi

\[
\det(A)=\det(P)\prod_{i=1}^n u_{ii}.
\]

Le signe de `det(P)` est `(-1)^s`, où `s` est le nombre d'inversions de la permutation.

## 5. Vérification et limites

On peut contrôler la factorisation avec `R=PA-LU`, puis mesurer le résidu `r=Ax-b`. Un faible résidu ne garantit pas une faible erreur sur la solution si `A` est mal conditionnée.

Complexités : factorisation `O(n^3)`, substitutions `O(n^2)`, déterminant après factorisation `O(n)`, mémoire `O(n^2)`.

Le seuil de pivot actuel est absolu et ne tient pas compte de l'échelle de la matrice. Les prochaines versions étudieront les seuils relatifs, le conditionnement et le raffinement itératif.

# Fondements mathématiques — v0.1

## 1. Problème étudié

On cherche \(x\in\mathbb{R}^n\) tel que

\[
Ax=b,
\]

où \(A\in\mathbb{R}^{n\times n}\) et \(b\in\mathbb{R}^n\).

## 2. Élimination de Gauss

À l'étape \(k\), on choisit un pivot dans la colonne \(k\), parmi les lignes \(k,\ldots,n\). Le pivot partiel choisit

\[
p=\operatorname*{arg\,max}_{i\geq k}|a_{ik}|.
\]

On échange les lignes \(k\) et \(p\), puis pour chaque \(i>k\), on calcule

\[
m_{ik}=\frac{a_{ik}}{a_{kk}},
\]

et on effectue

\[
L_i\leftarrow L_i-m_{ik}L_k.
\]

La matrice devient triangulaire supérieure. On résout ensuite par substitution arrière :

\[
x_i=\frac{b_i-\sum_{j=i+1}^{n}u_{ij}x_j}{u_{ii}}.
\]

## 3. Pourquoi le pivot partiel ?

Un pivot nul empêche la division. Un pivot très petit peut amplifier les erreurs d'arrondi. Le pivot partiel choisit le coefficient de plus grande valeur absolue dans la partie restante de la colonne.

Cela améliore généralement le comportement numérique, sans garantir une précision parfaite pour tout problème.

## 4. Résidu

Après calcul, on mesure

\[
r=Ax-b,\qquad \|r\|_2=
\sqrt{\sum_{i=1}^{n}(Ax-b)_i^2}.
\]

Un petit résidu indique que la solution calculée satisfait bien les équations au sens direct. Il ne garantit pas à lui seul que l'erreur sur \(x\) soit petite : le conditionnement de \(A\) intervient également.

## 5. Complexité

L'élimination demande environ \(n^3/3\) opérations arithmétiques dominantes, donc une complexité en temps \(O(n^3)\). La matrice de travail utilise \(O(n^2)\) mémoire.

## 6. Limites de la version 0.1

- Le seuil de pivot est absolu ; il dépend donc de l'échelle des coefficients.
- Les nombres flottants sont soumis aux erreurs d'arrondi.
- Les matrices creuses ne sont pas optimisées.
- Il n'y a pas encore de calcul de conditionnement.
- Les grandes matrices sont lentes avec les listes Python.

Ces limites constituent des pistes de recherche et d'amélioration.

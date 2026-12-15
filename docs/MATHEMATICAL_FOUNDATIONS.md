# Fondements mathématiques

## Valeurs propres
Un couple propre vérifie `A v = lambda v`, avec `v != 0`. Le quotient de Rayleigh est `rho(v)=v^T A v/(v^T v)` et le résidu est `||Av-rho(v)v||_2`. Le résidu mesure directement le défaut de l'équation propre.

## Méthode de la puissance
On itère `x_(k+1)=A x_k/||A x_k||_2`. Si A est diagonalisable et possède une valeur propre dominante unique en module `|lambda_1|>|lambda_2|>=...`, et si `x_0` a une composante non nulle dans la direction propre associée, la direction de `x_k` converge vers celle de `v_1`. Le facteur asymptotique de convergence est gouverné par `|lambda_2/lambda_1|`. Si deux valeurs propres ont le même module dominant, la convergence peut échouer ou osciller.

## Itération inverse et décalage
Pour un décalage `mu`, on applique la puissance à `(A-mu I)^(-1)` sans former explicitement l'inverse : on résout `(A-mu I)y_k=x_k`. La valeur propre de A la plus proche de mu correspond à la valeur propre dominante en module de l'inverse. `mu=0` cible généralement la valeur propre de plus petit module, si A est inversible. Un décalage exactement égal à une valeur propre rend le système singulier.

## Limites numériques
Les algorithmes utilisent des nombres flottants et une tolérance absolue sur le résidu. Le choix de l'échelle, du vecteur initial et de la tolérance influence les résultats. Ces méthodes ne constituent pas un solveur certifié. Pour les matrices non symétriques, le quotient de Rayleigh réel ne décrit pas les valeurs propres complexes ; cette version traite le cas réel et les exemples à valeurs propres réelles.

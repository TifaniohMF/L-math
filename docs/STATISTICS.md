# Probabilités et statistiques — L-math v0.7.0

## Statistiques descriptives

Pour un échantillon `x_1,...,x_n`, la moyenne est

\[\bar{x}=\frac1n\sum_{i=1}^n x_i.\]

La variance empirique corrigée est

\[s^2=\frac1{n-1}\sum_{i=1}^n(x_i-\bar{x})^2,\quad n\ge2.\]

L'écart-type empirique vaut `s = sqrt(s²)`. La médiane est le quantile central empirique.

## Lois usuelles

- Normale : densité `φ(x; μ, σ)` et fonction de répartition `Φ(x; μ, σ)`.
- Binomiale : `P(X=k)=C(n,k)p^k(1-p)^(n-k)`.
- Poisson : `P(X=k)=exp(-λ) λ^k/k!`.

Les fonctions valident les paramètres de base et renvoient des nombres flottants.

## Intervalle de confiance normal

L'intervalle implémenté est

\[\bar{x}\pm z_{1-\alpha/2}\frac{\sigma}{\sqrt n}.\]

Lorsque `population_sigma` n'est pas fourni, `s` remplace `σ`. Il s'agit d'une approximation normale (et non d'un intervalle de Student) : elle est surtout indicative pour les grands échantillons et suppose des conditions adaptées.

## Monte-Carlo pour une intégrale

Pour `U_i` uniformes sur `[a,b]`,

\[I=\int_a^b f(x)\,dx\approx (b-a)\frac1N\sum_{i=1}^N f(U_i).\]

L'erreur-type estimée est

\[\widehat{SE}=|b-a|\frac{s_f}{\sqrt N},\]

où `s_f` est l'écart-type empirique des valeurs échantillonnées. La graine permet de reproduire l'expérience ; l'estimation reste aléatoire et n'est pas une borne déterministe.

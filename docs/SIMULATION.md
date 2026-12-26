# Simulation scientifique

## 1. Suite logistique

Le modèle logistique discret est défini par

\[
x_{n+1}=r x_n(1-x_n),\qquad x_0\in[0,1],\quad r\in[0,4].
\]

Il constitue un modèle simple de dynamique de population normalisée. Selon le paramètre \(r\), les trajectoires peuvent converger vers un point fixe, alterner entre plusieurs valeurs ou présenter un comportement chaotique.

L'exposant de Lyapunov est estimé par

\[
\lambda \approx \frac1N\sum_{n=0}^{N-1}
\log\left|r(1-2x_n)\right|.
\]

Une valeur négative est généralement associée à une orbite stable ; une valeur positive indique une sensibilité aux conditions initiales. Cette estimation dépend du transitoire éliminé et de la trajectoire observée. Elle n'est pas un certificat mathématique de chaos.

Exemple :

```bash
python -m lmath logistic examples/logistic_map.json --steps 20 --discard 100
```

## 2. Jeu de la vie de Conway

L'automate cellulaire utilise une grille finie et des bords morts. Chaque cellule possède huit voisines au maximum. À chaque génération :

- une cellule morte devient vivante si elle possède exactement trois voisines vivantes ;
- une cellule vivante survit si elle possède deux ou trois voisines vivantes ;
- dans les autres cas, elle meurt.

La fonction `life_step` calcule une génération et `life_simulate` retourne l'état initial suivi des états successifs.

```bash
python -m lmath life examples/life_blinker.json --generations 4
```

Dans l'affichage terminal, `#` désigne une cellule vivante et `.` une cellule morte.

## Limites

Ces outils sont conçus pour l'expérimentation pédagogique. Le modèle logistique est déterministe et scalaire. Le Jeu de la vie utilise une grille finie à bords morts ; il ne met pas en œuvre les conditions périodiques ni les grands optimiseurs de simulation.

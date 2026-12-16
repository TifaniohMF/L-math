# Équations différentielles ordinaires

MathLab résout les problèmes à valeur initiale scalaires
\[
 y'(t)=f(t,y(t)),\qquad y(t_0)=y_0.
\]
Sur une grille uniforme de pas \(h=(t_f-t_0)/N\), les méthodes disponibles sont :

- **Euler explicite**, ordre global 1 : \(y_{n+1}=y_n+h f(t_n,y_n)\).
- **Heun** (Euler amélioré), ordre global 2 : prédiction d'Euler puis moyenne des pentes aux deux extrémités.
- **Runge–Kutta classique RK4**, ordre global 4 :
\[
 k_1=f(t_n,y_n),\quad k_2=f(t_n+h/2,y_n+hk_1/2),\\
 k_3=f(t_n+h/2,y_n+hk_2/2),\quad k_4=f(t_n+h,y_n+hk_3),
\]
\[
 y_{n+1}=y_n+\frac h6(k_1+2k_2+2k_3+k_4).
\]

L'API Python `solve_ivp(rhs, t0, y0, t_end, steps=100, method="rk4")`
accepte une fonction Python `rhs(t, y)` et renvoie les listes des temps et
approximations. L'intégration rétrograde est également permise si `t_end < t0`.

## Exemple

Pour \(y'=-y\), \(y(0)=1\), la solution exacte est \(y(t)=e^{-t}\).
À \(t=1\), elle vaut environ 0,3678794412. La commande suivante compare
la valeur numérique à cette référence :

```bash
python -m mathlab ode examples/ode_decay.json --method rk4 --steps 10
```

Les méthodes explicites ne sont pas universellement stables. Pour les problèmes
raides, un solveur implicite ou adaptatif peut être nécessaire ; il n'est pas
encore inclus dans cette version.

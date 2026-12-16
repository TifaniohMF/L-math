"""Solveur de problèmes à valeur initiale pour les EDO scalaires."""
import math


def _validate(t0, y0, t_end, steps):
    t0, y0, t_end = float(t0), float(y0), float(t_end)
    if not all(math.isfinite(v) for v in (t0, y0, t_end)):
        raise ValueError("t0, y0 et t_end doivent être finis")
    if t0 == t_end:
        raise ValueError("t0 et t_end doivent être différents")
    if not isinstance(steps, int) or isinstance(steps, bool) or steps <= 0:
        raise ValueError("steps doit être un entier strictement positif")
    return t0, y0, t_end


def solve_ivp(rhs, t0, y0, t_end, steps=100, method="rk4"):
    """Résout y'=rhs(t,y), y(t0)=y0 sur une grille uniforme.

    Retourne deux listes (temps, valeurs). Méthodes: euler, heun, rk4.
    Le sens d'intégration peut être direct ou rétrograde.
    """
    if not callable(rhs):
        raise TypeError("rhs doit être une fonction callable")
    t0, y, t_end = _validate(t0, y0, t_end, steps)
    if method not in ("euler", "heun", "rk4"):
        raise ValueError("Méthode inconnue : euler, heun ou rk4")
    h = (t_end - t0) / steps
    times, values = [t0], [y]
    t = t0
    for _ in range(steps):
        k1 = float(rhs(t, y))
        if method == "euler":
            y += h * k1
        elif method == "heun":
            k2 = float(rhs(t + h, y + h * k1))
            y += h * (k1 + k2) / 2.0
        else:
            k2 = float(rhs(t + h/2, y + h*k1/2))
            k3 = float(rhs(t + h/2, y + h*k2/2))
            k4 = float(rhs(t + h, y + h*k3))
            y += h * (k1 + 2*k2 + 2*k3 + k4) / 6.0
        t = t0 + (len(times)) * h
        if not math.isfinite(y):
            raise ArithmeticError("La solution numérique n'est pas finie")
        times.append(t)
        values.append(y)
    return times, values


def final_value(rhs, t0, y0, t_end, steps=100, method="rk4"):
    """Retourne uniquement l'approximation au temps final."""
    return solve_ivp(rhs, t0, y0, t_end, steps, method)[1][-1]

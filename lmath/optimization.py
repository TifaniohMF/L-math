"""Outils légers d'optimisation numérique sans dépendance externe."""
import math


def _vector(values, name):
    result = [float(v) for v in values]
    if not result or not all(math.isfinite(v) for v in result):
        raise ValueError("{} doit être un vecteur non vide de valeurs finies".format(name))
    return result


def quadratic_value(Q, b, x, c=0.0):
    """Évalue f(x)=1/2 x^T Q x + b^T x + c."""
    x = _vector(x, "x")
    b = _vector(b, "b")
    n = len(x)
    if len(b) != n or len(Q) != n or any(len(row) != n for row in Q):
        raise ValueError("Dimensions incompatibles entre Q, b et x")
    qx = [sum(float(Q[i][j]) * x[j] for j in range(n)) for i in range(n)]
    return 0.5 * sum(x[i] * qx[i] for i in range(n)) + sum(b[i] * x[i] for i in range(n)) + float(c)


def quadratic_gradient(Q, b, x):
    """Gradient de la forme quadratique (Q doit être symétrique)."""
    x = _vector(x, "x")
    b = _vector(b, "b")
    n = len(x)
    if len(b) != n or len(Q) != n or any(len(row) != n for row in Q):
        raise ValueError("Dimensions incompatibles entre Q, b et x")
    if any(abs(float(Q[i][j]) - float(Q[j][i])) > 1e-12 for i in range(n) for j in range(n)):
        raise ValueError("Q doit être symétrique")
    return [sum(float(Q[i][j]) * x[j] for j in range(n)) + b[i] for i in range(n)]


def numerical_gradient(function, x, step=1e-6):
    """Gradient par différences finies centrées."""
    x = _vector(x, "x")
    if step <= 0 or not math.isfinite(step):
        raise ValueError("step doit être strictement positif et fini")
    grad = []
    for i in range(len(x)):
        xp, xm = x[:], x[:]
        xp[i] += step
        xm[i] -= step
        grad.append((float(function(xp)) - float(function(xm))) / (2.0 * step))
    return grad


def _project(x, bounds):
    if bounds is None:
        return x[:]
    lower, upper = bounds
    if len(lower) != len(x) or len(upper) != len(x):
        raise ValueError("Les bornes doivent avoir la même dimension que x")
    result = []
    for value, lo, hi in zip(x, lower, upper):
        lo, hi = float(lo), float(hi)
        if lo > hi:
            raise ValueError("Chaque borne inférieure doit être <= à la borne supérieure")
        result.append(min(max(value, lo), hi))
    return result


def gradient_descent(function, gradient, x0, learning_rate=1.0, tol=1e-8,
                     max_iter=10000, line_search=True, bounds=None):
    """Descente de gradient avec recherche Armijo facultative et projection boîte.

    Retourne un dictionnaire contenant x, f, gradient_norm, iterations,
    converged et history. Les contraintes de boîte sont facultatives.
    """
    x = _project(_vector(x0, "x0"), bounds)
    if learning_rate <= 0 or tol <= 0 or max_iter < 1:
        raise ValueError("learning_rate, tol et max_iter doivent être positifs")
    history = []
    converged = False
    for iteration in range(max_iter + 1):
        fx = float(function(x))
        if not math.isfinite(fx):
            raise ValueError("La fonction objectif a produit une valeur non finie")
        g = _vector(gradient(x), "gradient")
        if len(g) != len(x):
            raise ValueError("Le gradient et x doivent avoir la même dimension")
        # Gradient projeté : les composantes bloquées sur une borne ne poussent
        # pas vers l'extérieur du domaine admissible.
        pg = g[:]
        if bounds is not None:
            lo, hi = bounds
            for i in range(len(x)):
                if (x[i] <= float(lo[i]) and g[i] > 0) or (x[i] >= float(hi[i]) and g[i] < 0):
                    pg[i] = 0.0
        norm = math.sqrt(sum(v * v for v in pg))
        history.append({"iteration": iteration, "value": fx, "gradient_norm": norm})
        if norm <= tol:
            converged = True
            break
        if iteration == max_iter:
            break
        alpha = float(learning_rate)
        directional = sum(g[i] * ( _project([x[j] - alpha * pg[j] for j in range(len(x))], bounds)[i] - x[i]) for i in range(len(x)))
        candidate = _project([x[i] - alpha * pg[i] for i in range(len(x))], bounds)
        if line_search:
            # Armijo avec repli géométrique ; évite d'accepter une hausse de f.
            for _ in range(60):
                candidate_value = float(function(candidate))
                displacement = [candidate[i] - x[i] for i in range(len(x))]
                slope = sum(g[i] * displacement[i] for i in range(len(x)))
                if math.isfinite(candidate_value) and candidate_value <= fx + 1e-4 * slope:
                    break
                alpha *= 0.5
                candidate = _project([x[i] - alpha * pg[i] for i in range(len(x))], bounds)
            else:
                break
        else:
            candidate_value = float(function(candidate))
            if not math.isfinite(candidate_value) or candidate_value > fx:
                break
        if candidate == x:
            break
        x = candidate
    final_value = float(function(x))
    final_gradient = _vector(gradient(x), "gradient")
    final_norm = math.sqrt(sum(v * v for v in final_gradient))
    return {"x": x, "value": final_value, "gradient_norm": final_norm,
            "iterations": len(history) - 1, "converged": converged, "history": history}

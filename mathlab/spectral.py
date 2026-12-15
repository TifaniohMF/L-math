"""Méthodes spectrales élémentaires (bibliothèque standard uniquement)."""
from .errors import DimensionError, MathLabError
from .linalg import _square, matvec, vector_norm2, solve

class ConvergenceError(MathLabError, ArithmeticError):
    """La méthode n'a pas atteint la tolérance dans le nombre d'itérations."""

def _normalise(x, tol):
    n=vector_norm2(x)
    if n <= tol: raise ValueError("Le vecteur initial ne doit pas être nul")
    return [float(v)/n for v in x]

def rayleigh_quotient(A, x):
    """Quotient de Rayleigh x^T A x / x^T x."""
    _square(A)
    if len(x) != len(A): raise DimensionError("Dimension du vecteur incompatible")
    xx=sum(float(v)*float(v) for v in x)
    if xx == 0: raise ValueError("Le vecteur ne doit pas être nul")
    Ax=matvec(A,x)
    return sum(float(x[i])*Ax[i] for i in range(len(x)))/xx

def eigen_residual(A, x, eigenvalue):
    """Norme 2 de A*x - lambda*x."""
    Ax=matvec(A,x)
    if len(Ax) != len(x): raise DimensionError("Dimension du vecteur incompatible")
    return vector_norm2([Ax[i]-float(eigenvalue)*float(x[i]) for i in range(len(x))])

def power_iteration(A, x0=None, tol=1e-10, max_iter=1000):
    """Approxime la valeur propre de plus grand module. Retourne (lambda, v, itérations, résidu).

    La convergence requiert notamment une valeur propre dominante en module
    isolée et une projection initiale non nulle sur sa direction propre.
    """
    n=_square(A)
    if tol <= 0 or max_iter < 1: raise ValueError("tol et max_iter doivent être positifs")
    x=_normalise(x0 if x0 is not None else [1.0]*n, tol)
    for k in range(1,max_iter+1):
        y=matvec(A,x)
        if vector_norm2(y) <= tol: raise ValueError("Itération nulle : matrice probablement nilpotente ou direction annulée")
        x=_normalise(y,tol)
        lam=rayleigh_quotient(A,x)
        res=eigen_residual(A,x,lam)
        if res <= tol: return lam,x,k,res
    raise ConvergenceError("Méthode de la puissance non convergente après {} itérations (résidu {:.3e})".format(max_iter,res))

def inverse_power_iteration(A, x0=None, shift=0.0, tol=1e-10, max_iter=1000):
    """Itération inverse décalée : cible une valeur propre proche de shift.

    Résout (A-shift*I)y=x à chaque étape. shift=0 cible en général
    la valeur propre de plus petit module, si A est inversible.
    Retourne (lambda, v, itérations, résidu).
    """
    n=_square(A)
    if tol <= 0 or max_iter < 1: raise ValueError("tol et max_iter doivent être positifs")
    B=[[float(A[i][j])-(float(shift) if i==j else 0.0) for j in range(n)] for i in range(n)]
    x=_normalise(x0 if x0 is not None else [1.0]*n,tol)
    for k in range(1,max_iter+1):
        y=solve(B,x,tol=max(tol*1e-3,1e-15))
        x=_normalise(y,tol)
        lam=rayleigh_quotient(A,x)
        res=eigen_residual(A,x,lam)
        if res <= tol: return lam,x,k,res
    raise ConvergenceError("Itération inverse non convergente après {} itérations (résidu {:.3e})".format(max_iter,res))

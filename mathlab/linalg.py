"""Algèbre linéaire élémentaire de MathLab."""
from .errors import DimensionError, SingularMatrixError

def _validate_matrix(A, name="A"):
    if not isinstance(A, (list, tuple)) or not A: raise DimensionError("{} doit être non vide".format(name))
    if not isinstance(A[0], (list, tuple)) or not A[0]: raise DimensionError("{} doit avoir des colonnes".format(name))
    cols=len(A[0])
    for row in A:
        if not isinstance(row,(list,tuple)) or len(row)!=cols: raise DimensionError("{} doit être rectangulaire".format(name))
        if any(not isinstance(v,(int,float)) for v in row): raise TypeError("Coefficients numériques requis")
    return len(A),cols

def _square(A,b=None):
    n,m=_validate_matrix(A)
    if n!=m: raise DimensionError("A doit être carrée")
    if b is not None and len(b)!=n: raise DimensionError("Dimension de b incompatible")
    return n

def add_matrices(A,B):
    ra,ca=_validate_matrix(A,"A"); rb,cb=_validate_matrix(B,"B")
    if (ra,ca)!=(rb,cb): raise DimensionError("Dimensions incompatibles")
    return [[float(A[i][j])+float(B[i][j]) for j in range(ca)] for i in range(ra)]

def matrix_multiply(A,B):
    ra,ca=_validate_matrix(A,"A"); rb,cb=_validate_matrix(B,"B")
    if ca!=rb: raise DimensionError("Dimensions incompatibles")
    return [[sum(float(A[i][k])*float(B[k][j]) for k in range(ca)) for j in range(cb)] for i in range(ra)]

def matvec(A,x):
    r,c=_validate_matrix(A)
    if len(x)!=c: raise DimensionError("Longueur de vecteur incompatible")
    return [sum(float(A[i][j])*float(x[j]) for j in range(c)) for i in range(r)]

def vector_norm2(x): return sum(float(v)**2 for v in x)**0.5

def residual_norm(A,x,b):
    Ax=matvec(A,x)
    if len(Ax)!=len(b): raise DimensionError("Dimensions incompatibles")
    return vector_norm2([Ax[i]-float(b[i]) for i in range(len(b))])

def solve(A,b,tol=1e-12):
    """Résout Ax=b par élimination de Gauss avec pivotement partiel."""
    n=_square(A,b)
    if tol<0: raise ValueError("tol doit être positif ou nul")
    M=[[float(v) for v in row] for row in A]; rhs=[float(v) for v in b]
    for k in range(n):
        p=max(range(k,n),key=lambda i:abs(M[i][k]))
        if abs(M[p][k])<=tol: raise SingularMatrixError("Pivot trop petit")
        if p!=k: M[k],M[p]=M[p],M[k]; rhs[k],rhs[p]=rhs[p],rhs[k]
        for i in range(k+1,n):
            q=M[i][k]/M[k][k]; M[i][k]=0.0
            for j in range(k+1,n): M[i][j]-=q*M[k][j]
            rhs[i]-=q*rhs[k]
    x=[0.0]*n
    for i in range(n-1,-1,-1):
        if abs(M[i][i])<=tol: raise SingularMatrixError("Pivot nul")
        x[i]=(rhs[i]-sum(M[i][j]*x[j] for j in range(i+1,n)))/M[i][i]
    return x

def lu_factor(A,tol=1e-12):
    """Retourne L,U,p tels que P*A=L*U; p[i] désigne la ligne originale."""
    n=_square(A)
    if tol<0: raise ValueError("tol doit être positif ou nul")
    U=[[float(v) for v in row] for row in A]; L=[[0.0]*n for _ in range(n)]; p=list(range(n))
    for i in range(n): L[i][i]=1.0
    for k in range(n):
        pivot=max(range(k,n),key=lambda i:abs(U[i][k]))
        if abs(U[pivot][k])<=tol: raise SingularMatrixError("Pivot trop petit")
        if pivot!=k:
            U[k],U[pivot]=U[pivot],U[k]; p[k],p[pivot]=p[pivot],p[k]
            for j in range(k): L[k][j],L[pivot][j]=L[pivot][j],L[k][j]
        for i in range(k+1,n):
            q=U[i][k]/U[k][k]; L[i][k]=q; U[i][k]=0.0
            for j in range(k+1,n): U[i][j]-=q*U[k][j]
    return L,U,p

def lu_solve(L,U,permutation,b,tol=1e-12):
    """Résout Ax=b depuis PA=LU; la factorisation peut être réutilisée."""
    n,m=_validate_matrix(L,"L"); nu,mu=_validate_matrix(U,"U")
    if n!=m or nu!=mu or n!=nu or len(b)!=n or len(permutation)!=n: raise DimensionError("Dimensions incompatibles")
    if sorted(permutation)!=list(range(n)): raise DimensionError("Permutation invalide")
    if tol<0: raise ValueError("tol doit être positif ou nul")
    pb=[float(b[permutation[i]]) for i in range(n)]; y=[0.0]*n
    for i in range(n):
        if abs(L[i][i])<=tol: raise SingularMatrixError("Diagonale de L trop petite")
        y[i]=(pb[i]-sum(L[i][j]*y[j] for j in range(i)))/L[i][i]
    x=[0.0]*n
    for i in range(n-1,-1,-1):
        if abs(U[i][i])<=tol: raise SingularMatrixError("Diagonale de U trop petite")
        x[i]=(y[i]-sum(U[i][j]*x[j] for j in range(i+1,n)))/U[i][i]
    return x

def determinant(A,tol=1e-12):
    """Calcule det(A) par LU et parité de la permutation."""
    L,U,p=lu_factor(A,tol); inv=sum(1 for i in range(len(p)) for j in range(i+1,len(p)) if p[i]>p[j])
    d=-1.0 if inv%2 else 1.0
    for i in range(len(U)): d*=U[i][i]
    return d

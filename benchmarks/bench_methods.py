"""Comparaison indicative Gauss/LU, sans dépendance externe."""
import os, sys, random, statistics, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mathlab.linalg import lu_factor,lu_solve,solve,residual_norm

def system(n):
    rng=random.Random(2026+n); A=[[rng.uniform(-1,1) for _ in range(n)] for _ in range(n)]
    for i in range(n): A[i][i]+=n+2
    return A,[rng.uniform(-1,1) for _ in range(n)]

def measure(fn,repeats=3):
    ts=[]; result=None
    for _ in range(repeats):
        t=time.perf_counter(); result=fn(); ts.append(time.perf_counter()-t)
    return statistics.median(ts),result

def main():
    print("MathLab benchmark — temps indicatifs dépendants du matériel")
    for n in (10,20,40,60):
        A,b=system(n); tg,xg=measure(lambda:solve(A,b)); tlu,xlu=measure(lambda:lu_solve(*lu_factor(A),b))
        L,U,p=lu_factor(A); tr,xr=measure(lambda:lu_solve(L,U,p,b))
        print("n={:>3} Gauss={:.6f}s LU(total)={:.6f}s LU(reuse)={:.6f}s residu={:.2e}".format(n,tg,tlu,tr,residual_norm(A,xr,b)))
if __name__=="__main__": main()

"""Interface terminal MathLab."""
import argparse,json,sys
from . import __version__
from .errors import MathLabError
from .linalg import determinant,lu_factor,lu_solve,residual_norm,solve
from .spectral import inverse_power_iteration, power_iteration

def load(path):
    with open(path,encoding="utf-8") as f: d=json.load(f)
    if "A" not in d: raise ValueError("Clé A absente")
    return d

def main(argv=None):
    parser=argparse.ArgumentParser(prog="mathlab",description="Calcul mathématique")
    parser.add_argument("--version",action="version",version=__version__); sub=parser.add_subparsers(dest="cmd")
    p=sub.add_parser("solve"); p.add_argument("file"); p.add_argument("--method",choices=("gauss","lu"),default="gauss")
    p=sub.add_parser("lu"); p.add_argument("file")
    p=sub.add_parser("determinant"); p.add_argument("file")
    p=sub.add_parser("eigen"); p.add_argument("file"); p.add_argument("--method",choices=("power","inverse"),default="power"); p.add_argument("--shift",type=float,default=0.0); p.add_argument("--tol",type=float,default=1e-10); p.add_argument("--max-iter",type=int,default=1000)
    sub.add_parser("demo"); a=parser.parse_args(argv)
    try:
        if a.cmd=="solve":
            d=load(a.file); A,b=d["A"],d["b"]
            if a.method=="lu": L,U,p=lu_factor(A); x=lu_solve(L,U,p,b); label="LU avec pivotement"
            else: x=solve(A,b); label="Gauss avec pivotement"
            print("MATHLAB v{} — {}".format(__version__,label))
            for i,v in enumerate(x,1): print("x{} = {:.10g}".format(i,v))
            print("Résidu = {:.6e}".format(residual_norm(A,x,b)))
        elif a.cmd=="lu":
            L,U,p=lu_factor(load(a.file)["A"]); print("PA=LU; permutation:",p); print("L:",L); print("U:",U)
        elif a.cmd=="determinant": print("det(A) = {:.12g}".format(determinant(load(a.file)["A"])))
        elif a.cmd=="eigen":
            d=load(a.file); A=d["A"]; x0=d.get("x0")
            if a.method=="inverse": result=inverse_power_iteration(A,x0,shift=a.shift,tol=a.tol,max_iter=a.max_iter)
            else: result=power_iteration(A,x0,tol=a.tol,max_iter=a.max_iter)
            lam,v,it,res=result
            print("MATHLAB v{} — méthode spectrale {}".format(__version__,a.method))
            print("Valeur propre approx. = {:.12g}".format(lam)); print("Vecteur propre =",v); print("Itérations =",it); print("Résidu = {:.6e}".format(res))
        elif a.cmd=="demo":
            A,b=[[0.,2.],[1.,1.]],[4.,3.]; L,U,p=lu_factor(A); x=lu_solve(L,U,p,b)
            print("MATHLAB v{} — démonstration LU".format(__version__)); print("Permutation:",p); print("Solution:",x); print("det(A):",determinant(A)); print("Résidu:",residual_norm(A,x,b))
        else: parser.print_help()
        return 0
    except (OSError,ValueError,json.JSONDecodeError,MathLabError) as exc:
        print("Erreur:",exc,file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())

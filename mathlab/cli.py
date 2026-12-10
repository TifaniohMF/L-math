"""Interface terminal MathLab."""
import argparse,json,sys
from . import __version__
from .errors import MathLabError
from .linalg import determinant,lu_factor,lu_solve,residual_norm,solve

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
        elif a.cmd=="demo":
            A,b=[[0.,2.],[1.,1.]],[4.,3.]; L,U,p=lu_factor(A); x=lu_solve(L,U,p,b)
            print("MATHLAB v{} — démonstration LU".format(__version__)); print("Permutation:",p); print("Solution:",x); print("det(A):",determinant(A)); print("Résidu:",residual_norm(A,x,b))
        else: parser.print_help()
        return 0
    except (OSError,ValueError,json.JSONDecodeError,MathLabError) as exc:
        print("Erreur:",exc,file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())

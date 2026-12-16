"""Interface terminal MathLab."""
import argparse,json,sys
from . import __version__
from .errors import MathLabError
from .linalg import determinant,lu_factor,lu_solve,residual_norm,solve
from .approximation import lagrange_evaluate, newton_evaluate, polynomial_least_squares, polynomial_evaluate
from .spectral import inverse_power_iteration, power_iteration
from .numerical import differentiate, integrate
from .ode import solve_ivp

def load(path):
    with open(path,encoding="utf-8") as f: d=json.load(f)
    if not isinstance(d, dict): raise ValueError("Le JSON doit contenir un objet")
    return d

def main(argv=None):
    parser=argparse.ArgumentParser(prog="mathlab",description="Calcul mathématique")
    parser.add_argument("--version",action="version",version=__version__); sub=parser.add_subparsers(dest="cmd")
    p=sub.add_parser("solve"); p.add_argument("file"); p.add_argument("--method",choices=("gauss","lu"),default="gauss")
    p=sub.add_parser("lu"); p.add_argument("file")
    p=sub.add_parser("determinant"); p.add_argument("file")
    p=sub.add_parser("eigen"); p.add_argument("file"); p.add_argument("--method",choices=("power","inverse"),default="power"); p.add_argument("--shift",type=float,default=0.0); p.add_argument("--tol",type=float,default=1e-10); p.add_argument("--max-iter",type=int,default=1000)
    p=sub.add_parser("interpolate", help="Évaluer un interpolant polynomial")
    p.add_argument("file"); p.add_argument("--method",choices=("lagrange","newton"),default="newton"); p.add_argument("--at",type=float,required=True)
    p=sub.add_parser("fit", help="Ajustement polynomial par moindres carrés")
    p.add_argument("file"); p.add_argument("--degree",type=int,default=1); p.add_argument("--at",type=float)
    p=sub.add_parser("differentiate", help="Dériver numériquement un polynôme")
    p.add_argument("file"); p.add_argument("--at",type=float,required=True); p.add_argument("--step",type=float,default=1e-5)
    p.add_argument("--method",choices=("forward","backward","central"),default="central"); p.add_argument("--order",type=int,choices=(1,2),default=1)
    p=sub.add_parser("integrate", help="Intégrer numériquement un polynôme")
    p.add_argument("file"); p.add_argument("--a",type=float,required=True); p.add_argument("--b",type=float,required=True)
    p.add_argument("--n",type=int,default=100); p.add_argument("--method",choices=("left","right","midpoint","trapezoid","simpson"),default="simpson")
    p=sub.add_parser("ode", help="Résoudre une EDO y' = rate*y")
    p.add_argument("file"); p.add_argument("--method",choices=("euler","heun","rk4"),default="rk4")
    p.add_argument("--steps",type=int,default=100)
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
        elif a.cmd=="interpolate":
            d=load(a.file)
            if "x" not in d or "y" not in d: raise ValueError("Le fichier doit contenir x et y")
            fn=lagrange_evaluate if a.method=="lagrange" else newton_evaluate
            value=fn(d["x"],d["y"],a.at)
            print("MATHLAB v{} — interpolation {}".format(__version__,a.method))
            print("P({:.10g}) = {:.12g}".format(a.at,value))
        elif a.cmd=="fit":
            d=load(a.file)
            coeff,res=polynomial_least_squares(d["x"],d["y"],a.degree)
            print("MATHLAB v{} — moindres carrés (degré {})".format(__version__,a.degree))
            print("Coefficients (puissances croissantes) =",coeff)
            print("Norme du résidu = {:.6e}".format(res))
            if a.at is not None: print("P({:.10g}) = {:.12g}".format(a.at,polynomial_evaluate(coeff,a.at)))
        elif a.cmd=="differentiate":
            d=load(a.file); value=differentiate(d["coefficients"],a.at,h=a.step,method=a.method,order=a.order)
            print("MATHLAB v{} — dérivation numérique".format(__version__))
            print("Dérivée d'ordre {} en x={} = {:.12g}".format(a.order,a.at,value))
            print("Méthode = {}; pas = {}".format(a.method,a.step))
        elif a.cmd=="integrate":
            d=load(a.file); value=integrate(d["coefficients"],a.a,a.b,n=a.n,method=a.method)
            print("MATHLAB v{} — intégration numérique".format(__version__))
            print("Intégrale approx. = {:.12g}".format(value))
            print("Intervalle = [{}, {}]; sous-intervalles = {}; méthode = {}".format(a.a,a.b,a.n,a.method))
        elif a.cmd=="ode":
            d=load(a.file)
            if d.get("equation") != "linear_homogeneous":
                raise ValueError("equation doit valoir linear_homogeneous")
            rate=float(d["rate"]); t0=float(d.get("t0",0)); y0=float(d["y0"]); tend=float(d["t_end"])
            times, values=solve_ivp(lambda t,y: rate*y,t0,y0,tend,a.steps,a.method)
            print("MATHLAB v{} — résolution EDO ({})".format(__version__,a.method))
            print("Pas = {:.12g}; étapes = {}".format((tend-t0)/a.steps,a.steps))
            print("y({:.10g}) approx. = {:.12g}".format(tend,values[-1]))
            if "exact" in d:
                exact=float(d["exact"])
                print("Valeur exacte = {:.12g}".format(exact))
                print("Erreur absolue = {:.6e}".format(abs(values[-1]-exact)))
            print("Premiers points:")
            for t,y in list(zip(times,values))[:min(6,len(times))]: print("  t={:.6g}, y={:.12g}".format(t,y))
        elif a.cmd=="demo":
            A,b=[[0.,2.],[1.,1.]],[4.,3.]; L,U,p=lu_factor(A); x=lu_solve(L,U,p,b)
            print("MATHLAB v{} — démonstration LU".format(__version__)); print("Permutation:",p); print("Solution:",x); print("det(A):",determinant(A)); print("Résidu:",residual_norm(A,x,b))
        else: parser.print_help()
        return 0
    except (OSError,ValueError,json.JSONDecodeError,MathLabError) as exc:
        print("Erreur:",exc,file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())

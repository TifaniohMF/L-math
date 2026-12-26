"""Interface terminal L-math."""
import argparse,json,sys
from . import __version__
from .errors import LMathError
from .linalg import determinant,lu_factor,lu_solve,residual_norm,solve
from .approximation import lagrange_evaluate, newton_evaluate, polynomial_least_squares, polynomial_evaluate
from .spectral import inverse_power_iteration, power_iteration
from .numerical import differentiate, integrate
from .ode import solve_ivp
from .statistics import describe, confidence_interval_mean, normal_pdf, normal_cdf, binomial_pmf, poisson_pmf, monte_carlo_integral
from .optimization import quadratic_value, quadratic_gradient, gradient_descent
from .simulation import logistic_map, logistic_lyapunov_exponent, life_simulate

def load(path):
    with open(path,encoding="utf-8") as f: d=json.load(f)
    if not isinstance(d, dict): raise ValueError("Le JSON doit contenir un objet")
    return d

def main(argv=None):
    parser=argparse.ArgumentParser(prog="lmath",description="L-math — laboratoire de mathématiques numériques")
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
    p=sub.add_parser("stats", help="Statistiques descriptives d'un échantillon JSON")
    p.add_argument("file"); p.add_argument("--confidence",type=float,default=0.95)
    p=sub.add_parser("monte-carlo", help="Estimer une intégrale par Monte-Carlo")
    p.add_argument("file"); p.add_argument("--a",type=float,required=True); p.add_argument("--b",type=float,required=True)
    p.add_argument("--samples",type=int,default=10000); p.add_argument("--seed",type=int,default=42)
    p=sub.add_parser("minimize", help="Minimiser une fonction quadratique par descente de gradient")
    p.add_argument("file"); p.add_argument("--tol",type=float,default=1e-8)
    p.add_argument("--max-iter",type=int,default=10000); p.add_argument("--learning-rate",type=float,default=1.0)
    p.add_argument("--no-line-search",action="store_true")
    p=sub.add_parser("logistic", help="Simuler la suite logistique")
    p.add_argument("file"); p.add_argument("--steps",type=int,default=20)
    p.add_argument("--discard",type=int,default=0)
    p=sub.add_parser("life", help="Simuler le Jeu de la vie de Conway")
    p.add_argument("file"); p.add_argument("--generations",type=int,default=1)
    sub.add_parser("demo"); a=parser.parse_args(argv)
    try:
        if a.cmd=="solve":
            d=load(a.file); A,b=d["A"],d["b"]
            if a.method=="lu": L,U,p=lu_factor(A); x=lu_solve(L,U,p,b); label="LU avec pivotement"
            else: x=solve(A,b); label="Gauss avec pivotement"
            print("L-MATH v{} — {}".format(__version__,label))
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
            print("L-MATH v{} — méthode spectrale {}".format(__version__,a.method))
            print("Valeur propre approx. = {:.12g}".format(lam)); print("Vecteur propre =",v); print("Itérations =",it); print("Résidu = {:.6e}".format(res))
        elif a.cmd=="interpolate":
            d=load(a.file)
            if "x" not in d or "y" not in d: raise ValueError("Le fichier doit contenir x et y")
            fn=lagrange_evaluate if a.method=="lagrange" else newton_evaluate
            value=fn(d["x"],d["y"],a.at)
            print("L-MATH v{} — interpolation {}".format(__version__,a.method))
            print("P({:.10g}) = {:.12g}".format(a.at,value))
        elif a.cmd=="fit":
            d=load(a.file)
            coeff,res=polynomial_least_squares(d["x"],d["y"],a.degree)
            print("L-MATH v{} — moindres carrés (degré {})".format(__version__,a.degree))
            print("Coefficients (puissances croissantes) =",coeff)
            print("Norme du résidu = {:.6e}".format(res))
            if a.at is not None: print("P({:.10g}) = {:.12g}".format(a.at,polynomial_evaluate(coeff,a.at)))
        elif a.cmd=="differentiate":
            d=load(a.file); value=differentiate(d["coefficients"],a.at,h=a.step,method=a.method,order=a.order)
            print("L-MATH v{} — dérivation numérique".format(__version__))
            print("Dérivée d'ordre {} en x={} = {:.12g}".format(a.order,a.at,value))
            print("Méthode = {}; pas = {}".format(a.method,a.step))
        elif a.cmd=="integrate":
            d=load(a.file); value=integrate(d["coefficients"],a.a,a.b,n=a.n,method=a.method)
            print("L-MATH v{} — intégration numérique".format(__version__))
            print("Intégrale approx. = {:.12g}".format(value))
            print("Intervalle = [{}, {}]; sous-intervalles = {}; méthode = {}".format(a.a,a.b,a.n,a.method))
        elif a.cmd=="ode":
            d=load(a.file)
            if d.get("equation") != "linear_homogeneous":
                raise ValueError("equation doit valoir linear_homogeneous")
            rate=float(d["rate"]); t0=float(d.get("t0",0)); y0=float(d["y0"]); tend=float(d["t_end"])
            times, values=solve_ivp(lambda t,y: rate*y,t0,y0,tend,a.steps,a.method)
            print("L-MATH v{} — résolution EDO ({})".format(__version__,a.method))
            print("Pas = {:.12g}; étapes = {}".format((tend-t0)/a.steps,a.steps))
            print("y({:.10g}) approx. = {:.12g}".format(tend,values[-1]))
            if "exact" in d:
                exact=float(d["exact"])
                print("Valeur exacte = {:.12g}".format(exact))
                print("Erreur absolue = {:.6e}".format(abs(values[-1]-exact)))
            print("Premiers points:")
            for t,y in list(zip(times,values))[:min(6,len(times))]: print("  t={:.6g}, y={:.12g}".format(t,y))
        elif a.cmd=="stats":
            d=load(a.file); values=d.get("data")
            if not isinstance(values,list): raise ValueError("Le JSON doit contenir une liste 'data'")
            result=describe(values)
            print("L-MATH v{} — statistiques descriptives".format(__version__))
            for key,value in result.items(): print("{} = {}".format(key,value))
            if len(values)>1:
                lo,hi=confidence_interval_mean(values,a.confidence)
                print("IC {:.1%} de la moyenne = [{:.10g}, {:.10g}]".format(a.confidence,lo,hi))
        elif a.cmd=="monte-carlo":
            d=load(a.file)
            if d.get("function")!="polynomial": raise ValueError("Ce fichier doit déclarer function='polynomial'")
            coeff=d.get("coefficients")
            if not isinstance(coeff,list): raise ValueError("Le JSON doit contenir 'coefficients'")
            value,error=monte_carlo_integral(lambda x: sum(c*x**i for i,c in enumerate(coeff)),a.a,a.b,a.samples,a.seed)
            print("L-MATH v{} — intégration Monte-Carlo".format(__version__))
            print("Estimation = {:.12g}".format(value)); print("Erreur-type estimée = {:.6e}".format(error))
            print("Échantillons = {}; seed = {}".format(a.samples,a.seed))
        elif a.cmd=="minimize":
            d=load(a.file)
            if d.get("objective") != "quadratic":
                raise ValueError("Le fichier doit déclarer objective='quadratic'")
            Q,b,x0=d["Q"],d["b"],d["x0"]; c=float(d.get("c",0.0))
            bounds=None
            if "bounds" in d:
                bounds=(d["bounds"]["lower"],d["bounds"]["upper"])
            result=gradient_descent(
                lambda x: quadratic_value(Q,b,x,c),
                lambda x: quadratic_gradient(Q,b,x), x0,
                learning_rate=a.learning_rate, tol=a.tol,
                max_iter=a.max_iter, line_search=not a.no_line_search,
                bounds=bounds)
            print("L-MATH v{} — optimisation par descente de gradient".format(__version__))
            print("Point obtenu =", [round(v,12) for v in result["x"]])
            print("Valeur objectif = {:.12g}".format(result["value"]))
            print("Norme du gradient = {:.6e}".format(result["gradient_norm"]))
            print("Itérations = {}; convergence = {}".format(result["iterations"], result["converged"]))
        elif a.cmd=="logistic":
            d=load(a.file)
            if d.get("model") != "logistic":
                raise ValueError("Le fichier doit déclarer model='logistic'")
            x0=float(d["x0"]); r=float(d["r"])
            values=logistic_map(x0,r,a.steps,a.discard)
            exponent=logistic_lyapunov_exponent(x0,r,max(100,a.steps),max(100,a.discard))
            print("L-MATH v{} — suite logistique".format(__version__))
            print("Paramètres : x0={}, r={}, itérations={}, transitoire={}".format(x0,r,a.steps,a.discard))
            for i,value in enumerate(values):
                print("x[{}] = {:.12g}".format(i+a.discard,value))
            print("Exposant de Lyapunov estimé = {:.8g}".format(exponent))
        elif a.cmd=="life":
            d=load(a.file)
            if d.get("model") != "life" or "grid" not in d:
                raise ValueError("Le fichier doit déclarer model='life' et fournir grid")
            states=life_simulate(d["grid"],a.generations)
            print("L-MATH v{} — Jeu de la vie de Conway".format(__version__))
            for generation,grid in enumerate(states):
                print("Génération {} — cellules vivantes : {}".format(
                    generation,sum(sum(row) for row in grid)))
                for row in grid:
                    print("".join("#" if cell else "." for cell in row))
                if generation != len(states)-1: print()
        elif a.cmd=="demo":
            A,b=[[0.,2.],[1.,1.]],[4.,3.]; L,U,p=lu_factor(A); x=lu_solve(L,U,p,b)
            print("L-MATH v{} — démonstration LU".format(__version__)); print("Permutation:",p); print("Solution:",x); print("det(A):",determinant(A)); print("Résidu:",residual_norm(A,x,b))
        else: parser.print_help()
        return 0
    except (OSError,ValueError,json.JSONDecodeError,LMathError) as exc:
        print("Erreur:",exc,file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())

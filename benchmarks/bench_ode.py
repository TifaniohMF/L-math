"""Compare les méthodes EDO sur y'=y, y(0)=1, t dans [0,1]."""
import math
import time
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mathlab.ode import final_value

exact = math.e
rhs = lambda t, y: y
print("Méthode | étapes | erreur absolue | temps (s)")
for method in ("euler", "heun", "rk4"):
    for n in (10, 100, 1000):
        start = time.perf_counter()
        value = final_value(rhs, 0, 1, 1, n, method)
        elapsed = time.perf_counter() - start
        print("{} | {} | {:.6e} | {:.6e}".format(method, n, abs(value-exact), elapsed))

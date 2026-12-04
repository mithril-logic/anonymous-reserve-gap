import numpy as np, sys
from chain import chain
from general import *
from scipy.optimize import minimize
from scale_helpers import chain_opt
n = int(sys.argv[1])
o, v, q = chain_opt(n)
q = list(q); q[-1] = 1-1e-7
m = len(v)
print("chain", n, o, "check AR:", np.round(ar_all(v, q), 8), "opt", opt(v, q))
x0 = pack(v, q)
cons = {'type': 'ineq', 'fun': lambda x: 1 - np.array(ar_all(*unpack(x, m)))}
r = minimize(lambda x: -opt(*unpack(x, m)), x0, method='SLSQP', constraints=[cons], options={'maxiter': 2000, 'ftol': 1e-14})
v2, q2 = unpack(r.x, m); A = ar_all(v2, q2)
print("slsqp", r.message, "opt", opt(v2, q2), "maxAR", max(A), "ratio", opt(v2, q2)/max(1, max(A)))
print("v", np.round(v2, 5)); print("q", np.round(q2, 5)); print("AR", np.round(A, 7))

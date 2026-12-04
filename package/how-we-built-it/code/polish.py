import json, numpy as np, sys
from chain import chain
from scale_helpers import fx, to_x
from scipy.optimize import minimize
d = json.load(open('chain_scan.json')); res = {}
for n in sys.argv[1:]:
    vs = d[n]['v'][:-1]; x = to_x(vs); best = fx(x)
    for rnd in range(3):
        r = minimize(fx, x, method='Nelder-Mead', options={'maxiter': 30000, 'xatol': 1e-12, 'fatol': 1e-15, 'adaptive': True})
        r = minimize(fx, r.x, method='BFGS', options={'gtol': 1e-13})
        if r.fun < best: best, x = r.fun, r.x
    o = chain(list(np.exp(np.cumsum(np.concatenate([[x[0]], -np.exp(x[1:])])))))
    res[n] = dict(opt=float(o[0]), v=[float(a) for a in o[1]], q=[float(a) for a in o[2]])
    print(n, "%.12f" % o[0], flush=True); json.dump(res, open("polish.json", "w"), indent=1)
json.dump(res, open('polish.json', 'w'), indent=1)

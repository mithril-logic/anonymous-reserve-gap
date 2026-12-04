# Warm-started BFGS on the equalised chain for n = 4..N total buyers; saves the parameters of every n.
import sys, json, numpy as np
from chain import chain
from scale_helpers import fx, to_x
from scipy.optimize import minimize
N = int(sys.argv[1]); out = {}
cur = [1.5698584]
for n in range(4, N+1):
    full = cur + [chain(cur)[1][-1]]
    best = None
    for pos in range(len(full)-1, max(len(full)-4, 0), -1):      # insert near the bottom (where new buyers go)
        g = (full[pos-1]*full[pos])**0.5
        c = sorted(cur+[g], reverse=True)
        if chain(c) is None: continue
        r = minimize(fx, to_x(c), method='BFGS', options={'gtol': 1e-12, 'maxiter': 20000})
        if best is None or r.fun < best.fun: best = r
    cur = list(np.exp(np.cumsum(np.concatenate([[best.x[0]], -np.exp(best.x[1:])]))))
    o = chain(cur)
    out[n] = dict(opt=float(o[0]), v=[float(a) for a in o[1]], q=[float(a) for a in o[2]])
    print(n, "%.12f" % o[0], "v1=%.6f vlast=%.6f gain=%.3e" % (o[1][0], o[1][-1], o[0] - out.get(n-1, {'opt': o[0]})['opt']), flush=True)
json.dump(out, open('chain_scan.json', 'w'), indent=1)

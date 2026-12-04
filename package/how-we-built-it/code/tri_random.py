# Contrarian: random-start SLSQP over general triangular instances (Tri(inf) + m free Tri(v,q)), not seeded from the chain.
import sys, numpy as np, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0, '.')
from general import ar_all, opt, unpack
from scipy.optimize import minimize
m = int(sys.argv[1]); starts = int(sys.argv[2]); rng = np.random.default_rng(int(sys.argv[3]))
best = 0
for s in range(starts):
    x0 = np.concatenate([[rng.uniform(-0.5, 1.5)], rng.uniform(-3, 0, m-1), rng.uniform(-3, 3, m)])
    v, q = unpack(x0, m)
    cons = {'type': 'ineq', 'fun': lambda x: 1 - np.array(ar_all(*unpack(x, m)))}
    try:
        r = minimize(lambda x: -opt(*unpack(x, m)), x0, method='SLSQP', constraints=[cons], options={'maxiter': 3000, 'ftol': 1e-14})
        v, q = unpack(r.x, m); A = max(ar_all(v, q)); val = opt(v, q)/max(1, A)
    except Exception as e: continue
    if val > best: best = val
    print("start %d ratio %.9f  q=%s" % (s, val, np.round(q, 3)), flush=True)
print("BEST %.9f" % best)

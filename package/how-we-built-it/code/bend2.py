# Contrarian lens v2: unconstrained ratio objective OPT / max(1, max_r AR(r)); each finite buyer = concave PWL revenue curve
# with K pieces, parametrised so concavity and monotone breakpoints hold automatically. Start: optimal triangular chain.
import sys, json, numpy as np, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, '.')
from pwl import *
from scale_helpers import chain_opt
from scipy.optimize import minimize
n = int(sys.argv[1]); K = int(sys.argv[2]); seed = int(sys.argv[3]); iters = int(sys.argv[4])
o0, v, q = chain_opt(n); m = len(v)
rng = np.random.default_rng(seed)
def enc(xs, sl, rho=0.0):
    dx = np.diff(np.concatenate([[0.0], xs])); w = np.log(np.maximum(dx, 1e-12))
    gaps = np.log(np.maximum(-np.diff(sl[:-1]), 1e-9)) if K > 2 else np.array([])
    return np.concatenate([w, [np.log(sl[0])], gaps, [np.log(rho + 1e-9)]])
def dec(z):
    w = z[:K]; dx = np.exp(w - w.max()); dx /= dx.sum(); xs = np.cumsum(dx); xs[-1] = 1.0
    s = [np.exp(z[K])]
    for g in z[K+1:2*K-1]: s.append(s[-1] - np.exp(g))
    rho = np.exp(z[2*K-1]) - 1e-9
    sK = (rho - np.dot(s, dx[:-1]))/dx[-1]
    if sK >= s[-1]: return None
    sl = np.array(s + [sK]); R = np.cumsum(sl*dx); R[-1] = max(rho, 0.0)
    return xs, R
def init_buyer(vi, qi):
    if qi >= 1:
        xs = np.linspace(1.0/K, 1.0, K); sl = vi - 1e-6*np.arange(K)
        return enc(xs, sl, rho=float(np.dot(sl, np.diff(np.concatenate([[0.0], xs])))))
    xs = np.concatenate([[qi], qi + (1-qi)*np.arange(1, K)/(K-1)])
    s2 = -vi*qi/(1-qi); sl = np.concatenate([[vi], s2 + 1e-7 - 1e-6*np.arange(K-1)])
    return enc(xs, sl, rho=0.0)
per = 2*K
Z0 = np.concatenate([init_buyer(a, b) for a, b in zip(v, q)])
def buyers(Z):
    bs = []
    for i in range(m):
        d = dec(Z[i*per:(i+1)*per])
        if d is None: return None
        xs, R = d
        if np.any(R[:-1] <= 0) or np.any(np.diff(xs) < 1e-9): return None
        bs.append(Buyer(xs, R))
    return bs
def rgrid(bs):
    bp = sorted(set(x for b in bs for x in b.breaks() if x > 1e-9))
    g = list(bp)
    for a, b in zip(bp[:-1], bp[1:]): g += list(a + (b-a)*np.array([0.2, 0.4, 0.6, 0.8, 0.95, 0.995]))
    g += list(bp[0]*np.array([0.2, 0.5, 0.8, 0.99]))
    return np.array(sorted(g))
def ratio(Z):
    try:
        bs = buyers(Z)
        if bs is None: return 0.0
        return opt(bs)/max(1.0, AR_curve(bs, rgrid(bs)).max())
    except Exception: return 0.0
r0 = ratio(Z0); print("chain n=%d OPT %.9f ; PWL-encoded start ratio %.9f" % (n, o0, r0), flush=True)
best = (r0, Z0)
for it in range(iters):
    Z = best[1] + (0.02 if it else 0.0)*rng.standard_normal(len(Z0))
    res = minimize(lambda z: -ratio(z), Z, method='Powell', options={'maxiter': 20000, 'xtol': 1e-9, 'ftol': 1e-12})
    if -res.fun > best[0]: best = (-res.fun, res.x)
    print("iter", it, "ratio %.9f best %.9f" % (-res.fun, best[0]), flush=True)
bs = buyers(best[1]); A = AR_curve(bs, np.linspace(1e-4, max(b.top for b in bs)*1.001, 40000))
print("FINAL ratio(grid-opt) %.9f ; dense-grid ratio %.9f" % (best[0], opt(bs)/max(1.0, A.max())))
for b in bs: print("  xs", np.round(b.x[1:], 5), "slopes", np.round(b.sl, 5), "R1", round(b.R[-1], 6))
json.dump({'n': n, 'K': K, 'seed': seed, 'Z': list(best[1]), 'ratio': best[0]}, open('bend2_%d_%d_%d.json' % (n, K, seed), 'w'))

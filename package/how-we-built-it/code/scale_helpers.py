import numpy as np
from chain import chain
from scipy.optimize import minimize
def fx(x):
    vs = np.exp(np.cumsum(np.concatenate([[x[0]], -np.exp(x[1:])])))
    r = chain(list(vs)); return -r[0] if r else 0.0
def to_x(vs):
    vs = np.asarray(vs); return np.concatenate([[np.log(vs[0])], np.log(-np.diff(np.log(vs)))])
def chain_opt(n):
    cur = [1.5698584]
    for k in range(4, n+1):
        full = cur + [chain(cur)[1][-1]]
        g = (full[-2]*full[-1])**0.5
        c = sorted(cur+[g], reverse=True)
        r = minimize(fx, to_x(c), method='BFGS', options={'gtol':1e-10})
        cur = list(np.exp(np.cumsum(np.concatenate([[r.x[0]], -np.exp(r.x[1:])]))))
    return chain(cur)

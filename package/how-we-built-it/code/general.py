# General triangular instance: buyer 0 = Tri(inf) scale 1; finite buyers (v_i, q_i) free. Maximise OPT s.t. AR(v_k) <= 1.
import numpy as np, json, sys
from chain import seg_int, chain
from scipy.optimize import minimize
def ar_all(v, q, nsub=4):
    # v strictly decreasing, q in (0,1]; returns list AR(v_k)
    m = len(v); c = [1.0]; out = []; I = 0.0; prev = None
    cs_full = [vi*qi/(1-qi) if qi < 1 else np.inf for vi, qi in zip(v, q)]
    for k in range(m):
        vk = v[k]
        if prev is not None:
            I += sum(seg_int(c, vk+(prev-vk)*i/nsub, vk+(prev-vk)*(i+1)/nsub) for i in range(nsub))
        # buyers with v_i >= v_k: 0..k ; F_i(v_k^-)
        P = np.prod([vk/(vk+cc) for cc in c]) * (vk/(vk+cs_full[k]) if np.isfinite(cs_full[k]) else 0.0)
        out.append(vk*(1-P) + I)
        c = c + [cs_full[k]]; prev = vk
    return out
def opt(v, q):
    o = 1.0; pr = 1.0
    for vi, qi in zip(v, q): o += vi*qi*pr; pr *= (1-qi)
    return o
def unpack(x, m):
    v = np.exp(np.cumsum(np.concatenate([[x[0]], -np.exp(x[1:m])])))
    q = 1/(1+np.exp(-x[m:]))
    return v, q
def pack(v, q):
    v = np.asarray(v); q = np.clip(np.asarray(q), 1e-9, 1-1e-9)
    return np.concatenate([[np.log(v[0])], np.log(-np.diff(np.log(v))), np.log(q/(1-q))])
if __name__ == '__main__':
    so = json.load(open('scale_out.json')) if len(sys.argv) < 2 else None

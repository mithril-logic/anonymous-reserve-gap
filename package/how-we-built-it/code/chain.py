# Numeric (float) evaluator for triangular OPT-vs-AR chains (JLTX equalisation).
# Buyer 0 = Tri(inf) with CDF p/(p+1); finite buyers Tri(v_k,q_k), CDF p/(p+c_k), c_k = v_k q_k/(1-q_k).
import numpy as np
GL_X, GL_W = np.polynomial.legendre.leggauss(48)

def seg_int(cs, a, b):
    # integral over [a,b] of S2(t) = 1 - prod_j t/(t+c_j) * (1 + sum_j c_j / t), active c's in cs
    t = 0.5*(b-a)*GL_X + 0.5*(b+a)
    cs = np.asarray(cs)[:, None]
    P = np.prod(t/(t+cs), axis=0)
    S = 1 - P*(1 + cs.sum(axis=0)/t)
    return 0.5*(b-a)*np.dot(GL_W, S)

def chain(vs, nsub=4):
    """vs: decreasing finite cut-offs v_1>...>v_{m-1}; last buyer (q=1) placed by AR=1.
    Returns OPT, v list, q list or None if infeasible."""
    cs = [1.0]          # buyer 0
    qs = []
    I = 0.0             # integral of S2 from current v_k to v_1
    prev = None
    for k, v in enumerate(vs):
        if prev is not None:
            # add integral over [v, prev] with active buyers cs (buyers 0..k-1)
            I += sum(seg_int(cs, v+(prev-v)*i/nsub, v+(prev-v)*(i+1)/nsub) for i in range(nsub))
        P = np.prod([v/(v+c) for c in cs])
        one_minus_q = (v + I - 1)/(v*P)
        if not (0 < one_minus_q < 1): return None
        q = 1 - one_minus_q
        qs.append(q); cs.append(v*q/(1-q)); prev = v
    # last buyer: point mass at w < prev with w + I(w) = 1
    def g(w):
        J = I + sum(seg_int(cs, w+(prev-w)*i/nsub, w+(prev-w)*(i+1)/nsub) for i in range(nsub)) if prev else 0
        return w + J - 1
    lo, hi = 1e-9, prev*(1-1e-12)
    if g(hi) < 0 or g(lo) > 0: return None
    for _ in range(80):
        mid = 0.5*(lo+hi)
        if g(mid) < 0: lo = mid
        else: hi = mid
    w = lo
    opt = 1.0; pr = 1.0
    for v, q in zip(vs, qs):
        opt += v*q*pr; pr *= (1-q)
    opt += w*pr
    return opt, list(vs)+[w], qs+[1.0]

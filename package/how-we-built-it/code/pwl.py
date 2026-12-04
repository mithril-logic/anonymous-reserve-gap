# Float evaluator: buyer 0 = Tri(inf) (G(t)=1/(t+1)); finite buyers with piecewise-linear concave revenue curves.
# Buyer given by vertices xs=[x1..xK] (0<x1<...<xK=1) and Rs=[R1..RK] (R>=0), with R0=0 at x0=0 and slopes strictly decreasing.
import numpy as np
GLX, GLW = np.polynomial.legendre.leggauss(24)
class Buyer:
    def __init__(s, xs, Rs):
        s.x = np.concatenate([[0.0], xs]); s.R = np.concatenate([[0.0], Rs])
        s.sl = np.diff(s.R)/np.diff(s.x)                       # slopes s_1..s_K (virtual values per quantile piece)
        s.a = s.R[:-1] - s.sl*s.x[:-1]                          # intercepts a_j (a_1=0)
        s.vv = s.R[1:]/s.x[1:]                                  # value at vertex x_j (decreasing)
        s.top = s.sl[0]                                         # top value (atom of mass x1)
    def G(s, t):
        """P(X >= t) for t array; left-closed (includes atom at t == top). For continuous part uses a_j/(t-s_j)."""
        t = np.asarray(t, float); g = np.zeros_like(t)
        g[t <= s.top] = s.x[1]
        for j in range(1, len(s.sl)):
            hi, lo = s.vv[j-1], s.vv[j]
            m = (t < hi) & (t >= lo)
            g[m] = s.a[j]/(t[m]-s.sl[j])
        g[t < s.vv[-1]] = 1.0
        return g
    def breaks(s): return list(s.vv)
def opt(buyers):
    # 1 + E[max_i phi_i^+]
    levels = sorted(set(float(x) for b in buyers for x in b.sl if x > 0), reverse=True)
    tot = 0.0
    ys = levels + [0.0]
    for k in range(len(levels)):
        y_hi, y_lo = ys[k], ys[k+1]       # on (y_lo, y_hi): P(phi_i > y) = quantile mass with slope >= y_hi
        prod = 1.0
        for b in buyers: prod *= 1 - b.x[np.searchsorted(-b.sl, -y_hi, side='right')]
        tot += (y_hi - y_lo)*(1-prod)
    return 1 + tot
def S2(buyers, t):
    Gs = [1/(t+1)] + [b.G(t) for b in buyers]
    F = [1-g for g in Gs]; PF = np.prod(F, axis=0)
    one = sum(g*np.prod([F[j] for j in range(len(F)) if j != i], axis=0) for i, g in enumerate(Gs))
    return 1 - PF - one
def AR_curve(buyers, rs):
    """AR at reserves rs (sorted ascending), using quadrature between all break points."""
    bp = sorted(set([0.0] + [x for b in buyers for x in b.breaks()]))
    top = bp[-1]
    pts = sorted(set(bp + [float(r) for r in rs if r <= top]))
    # cumulative integral from point to top
    cum = {top: 0.0}
    for lo, hi in zip(pts[::-1][1:], pts[::-1][:-1]):
        t = 0.5*(hi-lo)*GLX + 0.5*(hi+lo)
        cum[lo] = cum[hi] + 0.5*(hi-lo)*np.dot(GLW, S2(buyers, t))
    out = []
    for r in rs:
        if r > top: out.append(r/(r+1)); continue
        Gs = [1/(r+1)] + [float(b.G(np.array([r]))[0]) for b in buyers]
        p1 = 1 - np.prod([1-g for g in Gs])
        out.append(r*p1 + cum[r])
    return np.array(out)
def tri(v, q): return Buyer(np.array([q, 1.0]), np.array([v*q, 0.0]))

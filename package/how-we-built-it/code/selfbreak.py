# Step 5 self-attack: independent mpmath re-derivation (generic order-statistics formula, no partial fractions, no chain code)
# plus a dense scan of AR(r) over r in (0, 3*v_1] and r -> infinity, and a regularity check of every distribution.
import json, sys, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 40
d = json.load(open(sys.argv[1])); v = [mp.mpf(Fr(s).numerator)/Fr(s).denominator for s in d['v']]
q = [mp.mpf(Fr(s).numerator)/Fr(s).denominator for s in d['q']]
TOP = None
if 'top_v' in d:
    TOP = tuple(mp.mpf(Fr(d[k]).numerator)/Fr(d[k]).denominator for k in ('top_v', 'top_q'))
def F(i, t, left=False):
    # CDF of buyer i (i=0: Tri(inf)); left=True gives P(X < t)
    if i == 0:
        if TOP is None: return t/(t+1)
        V, Q = TOP
        if t > V or (t == V and not left): return mp.mpf(1)
        return (1-Q)*t/((1-Q)*t + V*Q)
    vi, qi = v[i-1], q[i-1]
    if t > vi or (t == vi and not left): return mp.mpf(1)
    return (1-qi)*t/((1-qi)*t + vi*qi)
N = len(v) + 1
def S2(t):
    Fs = [F(i, t) for i in range(N)]; P = mp.fprod(Fs)
    return 1 - P - mp.fsum((1-Fs[i])*mp.fprod(Fs[:i]+Fs[i+1:]) for i in range(N))
pts = sorted(set([mp.mpf(0)] + v))
def AR(r):
    p1 = 1 - mp.fprod(F(i, r, left=True) for i in range(N))
    brk = [r] + [x for x in sorted(v) if x > r]
    I = mp.fsum(mp.quad(S2, [a, b]) for a, b in zip(brk[:-1], brk[1:])) if len(brk) > 1 else 0
    return r*p1 + I
# OPT (Lemma 1, written independently): Tri(inf) gives 1; then buyers in decreasing v
opt = (1 if TOP is None else TOP[0]*TOP[1]) + (1 if TOP is None else 1-TOP[1])*mp.fsum(v[i]*q[i]*mp.fprod([1-q[j] for j in range(i)]) for i in range(len(v)))
print("OPT", mp.nstr(opt, 20))
ark = [AR(x) for x in v]; print("AR(v_k) max", mp.nstr(max(ark), 20), "min", mp.nstr(min(ark), 20))
mx = mp.mpf(0); arg = None
grid = [v[0]*3*k/4000 for k in range(1, 4001)]
for r in grid:
    a = AR(r)
    if a > mx: mx, arg = a, r
print("dense scan (4000 reserves in (0, 3 v_1]) max AR", mp.nstr(mx, 20), "at r =", mp.nstr(arg, 10))
print("AR(1e6) =", mp.nstr(AR(mp.mpf(10)**6), 15))
if TOP is not None: print("AR(V) =", mp.nstr(AR(TOP[0]), 20), " AR(V/2) =", mp.nstr(AR(TOP[0]/2), 20))
# regularity: for triangular Tri(v,q) the virtual value on [0,v) is -v q/(1-q) (constant) and the atom at v -> regular (concave revenue curve)
for i in range(len(v)):
    vi, qi = v[i], q[i]
    if qi < 1:
        t = vi/3; f = vi*qi*(1-qi)/((1-qi)*t+vi*qi)**2; phi = t - (1-F(i+1, t))/f
        assert abs(phi + vi*qi/(1-qi)) < mp.mpf(10)**-30
print("virtual value constant -v q/(1-q) below v for every Tri buyer: True")
top_ar = 1 if TOP is None else AR(TOP[0])
print("ratio OPT/max(AR at top, max AR(v_k), dense max) =", mp.nstr(opt/max(top_ar, max(ark), mx), 20))

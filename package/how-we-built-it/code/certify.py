#!/usr/bin/env python3
"""Certify OPT/AR for an instance {Tri(inf) with CDF p/(p+1)} U {Tri(v_k, q_k)}, k=1..m, v strictly decreasing, 0<q_k<1
except optionally q_m = 1 (point mass). OPT exact (JLTX Lemma 1). AR(v_k) as rigorous arb balls by two methods:
(A) closed-form partial-fraction antiderivatives, (B) rigorous quadrature flint.acb.integral.
sup_r AR(r) = max(1, max_k AR(v_k)) by the monotonicity argument in PROOF.md.
Usage: certify.py instance.json [prec_bits]"""
import json, sys
from fractions import Fraction as Fr
import flint
from flint import arb, acb, fmpq

def load(path):
    d = json.load(open(path))
    v = [Fr(s) for s in d["v"]]; q = [Fr(s) for s in d["q"]]
    assert len(v) == len(q) >= 1
    assert all(x > 0 for x in v) and all(v[i] > v[i+1] for i in range(len(v)-1)), "v must be positive, strictly decreasing"
    assert all(0 < x <= 1 for x in q) and all(x < 1 for x in q[:-1]), "0<q<1 (q=1 allowed only for the last buyer)"
    return v, q

def A(fr): return arb(fmpq(fr.numerator, fr.denominator))

def opt_exact(v, q):
    o, pr = (Fr(1), Fr(1)) if TOP is None else (TOP[0]*TOP[1], 1-TOP[1])
    for vi, qi in zip(v, q): o += vi*qi*pr; pr *= (1-qi)
    return o

TOP = None   # None -> Tri(inf) with CDF p/(p+1); else (V, Q) finite Tri(V, Q) as buyer 0 with V > v_1
def scales(v, q):
    # c_k = v_k q_k / (1-q_k); None for point mass
    c0 = Fr(1) if TOP is None else TOP[0]*TOP[1]/(1-TOP[1])
    return [c0] + [vi*qi/(1-qi) if qi < 1 else None for vi, qi in zip(v, q)]

def seg_pf(cs, a, b):
    """integral_a^b S2(t) dt, S2 = 1 - prod t/(t+c) - C t^(m-1)/prod(t+c); method A, partial fractions."""
    m = len(cs); ca = [A(c) for c in cs]; C = sum(ca, arb(0)); tot = arb(0)
    for j in range(m):
        den = arb(1)
        for i in range(m):
            if i != j: den *= (ca[i] - ca[j])
        Aj = (-ca[j])**m / den; Bj = (-ca[j])**(m-1) / den
        tot -= (Aj + C*Bj) * ((A(b) + ca[j]) / (A(a) + ca[j])).log()
    return tot

def seg_quad(cs, a, b):
    ca = [acb(A(c)) for c in cs]; C = sum(ca, acb(0)); m = len(cs)
    def f(t, analytic):
        P = acb(1); D = acb(1)
        for c in ca: P *= t/(t+c); D *= (t+c)
        return 1 - P - C * t**(m-1) / D
    return acb.integral(f, acb(A(a)), acb(A(b)), rel_tol=2**-90).real

def ar_values(v, q, seg):
    c = scales(v, q); out = []; I = arb(0)
    for k in range(len(v)):
        if k > 0: I += seg(c[:k+1], v[k], v[k-1])   # active on (v_k, v_{k-1}): buyer 0 and buyers 1..k-1 -> c[0..k-1]
        vk = A(v[k]); P = arb(1)
        for cc in c[:k+1]: P *= vk/(vk + A(cc))          # buyers 0..k-1 at v_k^-
        P *= (vk/(vk + A(c[k+1]))) if c[k+1] is not None else arb(0)   # buyer k itself (left limit)
        out.append(vk*(1-P) + I)
    return out

def main():
    global TOP
    path = sys.argv[1]; flint.ctx.prec = int(sys.argv[2]) if len(sys.argv) > 2 else 512
    v, q = load(path)
    d = json.load(open(path))
    if "top_v" in d:
        TOP = (Fr(d["top_v"]), Fr(d["top_q"])); assert TOP[0] > v[0] and 0 < TOP[1] < 1
        print("buyer 0: finite Tri(%s, %s)" % (d["top_v"], d["top_q"]))
    else: print("buyer 0: Tri(inf), CDF p/(p+1)")
    o = opt_exact(v, q)
    c = scales(v, q)
    # segment integral over (v_k, v_{k-1}) uses active scales c[0..k-1]; fix the indexing used above
    print("buyers (incl. buyer 0):", len(v)+1)
    print("OPT exact:", o, "~", float(o))
    arA = ar_values_fixed(v, q, seg_pf); arB = ar_values_fixed(v, q, seg_quad)
    mx = arb(1)
    ok = True
    for k, (x, y) in enumerate(zip(arA, arB)):
        agree = x.overlaps(y)
        ok &= agree
        print("AR(v_%d): A=%s  B=%s  overlap=%s" % (k+1, x.str(20, radius=True), y.str(20, radius=True), agree))
    ub = max([1.0] + [float(x.upper()) for x in arA])   # float only for display
    up = arb(1)
    for x in arA + arB: pass
    # rigorous: certified AR upper = max(1, max_k min(A.upper, B.upper)) taken as arb upper endpoints
    # r > v_1: Tri(inf) alone gives r/(r+1) < 1 with sup 1; a finite top buyer gives AR(V) = V*Q at r = V and 0 above V,
    # and r in (v_1, V) gives r*P(X_0 >= r) = r*c0/(r+c0) < V*c0/(V+c0) = V*Q  (increasing in r)
    U = arb(1) if TOP is None else A(TOP[0]*TOP[1])
    if TOP is not None: print("AR(V) = V*Q =", A(TOP[0]*TOP[1]).str(20))
    for x, y in zip(arA, arB):
        u = x.upper() if x.upper() < y.upper() else y.upper()
        U = U if U > u else u
    ratio_lb = (A(o) / U).lower()
    print("max AR upper bound:", U.str(25))
    print("certified ratio OPT/AR >=", ratio_lb.str(25))
    print("two methods overlap on every AR(v_k):", ok)
    print("ratio >= 2.1600:", bool(ratio_lb >= arb("2.16")))
    print("ratio > 2.16310706 (PR #811 certified):", bool(ratio_lb > arb("2.16310706")))
    print("CERT_OK" if ok else "CERT_FAIL")

def ar_values_fixed(v, q, seg):
    # explicit and simple indexing: c[0]=Tri(inf), c[k]=buyer k (1-based), v[k-1] its cut-off.
    c = scales(v, q); out = []; I = arb(0)
    for k in range(1, len(v)+1):
        vk = v[k-1]
        if k > 1:
            I += seg(c[:k], vk, v[k-2])          # t in (v_k, v_{k-1}): buyers 0..k-1 have support above t
        P = arb(1)
        for cc in c[:k]: P *= A(vk)/(A(vk) + A(cc))
        P *= (A(vk)/(A(vk) + A(c[k]))) if c[k] is not None else arb(0)
        out.append(A(vk)*(1-P) + I)
    return out

if __name__ == "__main__": main()

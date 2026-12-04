#!/usr/bin/env python3
"""Standalone checker (Python standard library only), written from the definition.
Instance: independent buyers, buyer 0 = Tri(V, Q), buyers k = 1..m = Tri(v_k, q_k) (q_m = 1 allowed: point mass),
Tri(v,q) CDF = (1-q)p/((1-q)p + vq) for p < v, 1 for p >= v.
OPT >= sequential posted prices V, v_1, ..., v_m (= JLTX Lemma 1), exact rational.
AR(r) = r P(X_(1) >= r) + int_r^inf P(X_(2) > t) dt; sup over r >= 0 is max(V Q, max_k AR(v_k)) (see verify-it-yourself/PROOF.md).
Integrals: exact rational partial fractions S2 = sum_j R_j/(t + c_j), logs bounded rigorously by integer interval arithmetic.
Prints PASS iff the certified ratio lower bound >= 2.1636405127100035 (and >= 2.16)."""
import json, sys, os, hashlib
from fractions import Fraction as Fr

PB = 700                      # fixed-point bits for log bounds
ONE = 1 << PB

def floor_div(a, b): return a // b
def ceil_div(a, b): return -((-a) // b)

def atanh_bounds(y):
    """y: Fraction, 0 <= y <= 1/3. Return integers (lo, hi) with lo/2^PB <= atanh(y) <= hi/2^PB."""
    ylo = floor_div(y.numerator << PB, y.denominator); yhi = ceil_div(y.numerator << PB, y.denominator)
    y2lo = floor_div(ylo*ylo, ONE); y2hi = ceil_div(yhi*yhi, ONE)
    plo, phi = ylo, yhi; slo = shi = 0; k = 0
    while True:
        slo += floor_div(plo, 2*k+1); shi += ceil_div(phi, 2*k+1)
        plo = floor_div(plo*y2lo, ONE); phi = ceil_div(phi*y2hi, ONE); k += 1
        if phi <= 4: break
    # tail: sum_{j>=k} y^(2j+1)/(2j+1) <= p_k / (1 - y^2) <= p_k * 9/8 (y <= 1/3), +slack for roundings
    shi += ceil_div(phi*9, 8) + k + 2
    slo -= k + 2
    return slo, shi

def log_bounds(x):
    """x: positive Fraction. Return (lo, hi) integers in units 2^-PB with lo <= 2^PB ln x <= hi."""
    e = x.numerator.bit_length() - x.denominator.bit_length()
    m = x / (Fr(2)**e) if e >= 0 else x * (Fr(2)**(-e))
    while m > Fr(4, 3): m /= 2; e += 1
    while m < Fr(2, 3): m *= 2; e -= 1
    y = (m - 1)/(m + 1); s = 1 if y >= 0 else -1
    alo, ahi = atanh_bounds(abs(y))
    llo, lhi = (2*alo, 2*ahi) if s > 0 else (-2*ahi, -2*alo)
    l2lo, l2hi = atanh_bounds(Fr(1, 3)); l2lo, l2hi = 2*l2lo, 2*l2hi      # ln 2 = 2 atanh(1/3)
    if e >= 0: return llo + e*l2lo, lhi + e*l2hi
    return llo + e*l2hi, lhi + e*l2lo

class Iv:
    """Interval [lo, hi] of Fractions."""
    def __init__(s, lo, hi=None): s.lo = Fr(lo); s.hi = Fr(lo if hi is None else hi)
    def __add__(s, o): o = o if isinstance(o, Iv) else Iv(o); return Iv(s.lo + o.lo, s.hi + o.hi)
    def scale(s, r): r = Fr(r); return Iv(r*s.lo, r*s.hi) if r >= 0 else Iv(r*s.hi, r*s.lo)

def ln_iv(x):
    lo, hi = log_bounds(Fr(x)); return Iv(Fr(lo, ONE), Fr(hi, ONE))

def poly_mul(a, b):
    out = [Fr(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i+j] += x*y
    return out
def poly_eval(p, t):
    r = Fr(0)
    for c in reversed(p): r = r*t + c
    return r

def seg_integral(cs, a, b):
    """int_a^b S2(t) dt, S2 = 1 - prod t/(t+c) - C t^(n-1)/prod(t+c) = N/D, exact residues, rigorous logs."""
    n = len(cs); assert len(set(cs)) == n, "scales must be distinct"
    D = [Fr(1)]
    for c in cs: D = poly_mul(D, [c, Fr(1)])                  # coefficients low -> high
    C = sum(cs, Fr(0))
    N = list(D); N[n] -= 1; N[n-1] -= C                        # D - t^n - C t^(n-1)
    assert N[n] == 0 and N[n-1] == 0, "degree check"
    dD = [i*D[i] for i in range(1, len(D))]
    tot = Iv(0); Rsum = Fr(0)
    for c in cs:
        R = poly_eval(N, -c) / poly_eval(dD, -c); Rsum += R
        tot = tot + ln_iv((b + c)/(a + c)).scale(R)
    assert Rsum == 0, "residues must sum to 0 (S2 = O(1/t^2))"
    return tot

def dec(x, n=24):
    """Decimal string of a Fraction, truncated toward -inf to n places (exact, no floats)."""
    x = Fr(x); s = "-" if x < 0 else ""; x = abs(x); ip = x.numerator // x.denominator
    fp = (x - ip) * 10**n; return "%s%d.%0*d" % (s, ip, n, fp.numerator // fp.denominator)

EXPECTED_SHA256 = "a5970952af7a980277977c09e58c54404441041ddd3c3492ac80963297577681"

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "object", "instance.json")
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    print("object sha256:", sha, "(matches INDEX.csv)" if sha == EXPECTED_SHA256 else "(DOES NOT MATCH the packaged object)")
    d = json.loads(raw)
    V, Q = Fr(d["top_v"]), Fr(d["top_q"]); v = [Fr(x) for x in d["v"]]; q = [Fr(x) for x in d["q"]]
    m = len(v)
    assert len(q) == m and m >= 1
    assert V > v[0] and all(v[i] > v[i+1] for i in range(m-1)) and v[-1] > 0, "cut-offs must be strictly decreasing"
    assert 0 < Q < 1 and all(0 < x < 1 for x in q[:-1]) and 0 < q[-1] <= 1, "probabilities out of range"
    # OPT lower bound (sequential posted pricing; equals OPT for triangular instances, JLTX Lemma 1)
    opt = V*Q; pr = 1 - Q
    for vi, qi in zip(v, q): opt += vi*qi*pr; pr *= (1 - qi)
    c = [V*Q/(1-Q)] + [vi*qi/(1-qi) if qi < 1 else None for vi, qi in zip(v, q)]
    # AR at every cut-off
    ar_max_hi = V*Q; I = Iv(0); lines = []
    for k in range(1, m+1):
        vk = v[k-1]
        if k > 1: I = I + seg_integral(c[:k], vk, v[k-2])     # gap (v_k, v_{k-1}): buyers 0..k-1 active
        P = Fr(1)
        for cc in c[:k]: P *= vk/(vk + cc)
        P *= vk/(vk + c[k]) if c[k] is not None else 0
        ar = I + vk*(1 - P)
        lines.append("AR(v_%d) in [%s, %s]" % (k, dec(ar.lo), dec(ar.hi)))
        assert ar.hi - ar.lo < Fr(1, 10**40), "interval too wide"
        ar_max_hi = max(ar_max_hi, ar.hi)
    for l in lines: print(l)
    ratio_lo = opt / ar_max_hi
    print("OPT (exact) ~ %s" % dec(opt))
    print("AR(V) = V*Q = %s" % (V*Q))
    print("sup_r AR <= %s" % dec(ar_max_hi, 30))
    print("certified OPT/AR >= %s" % dec(ratio_lo, 22))
    ok = ratio_lo >= Fr("2.1636405127100035") and ratio_lo >= Fr("2.16") and sha == EXPECTED_SHA256
    print("ratio >= 2.1636405127100035 (claimed), >= 2.16 (bank bar), object sha256 as packaged:", ok)
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    try: sys.exit(main())
    except Exception as e:
        print("error:", e); print("FAIL"); sys.exit(1)

# REPRODUCE verdict: myerson-vs-anonymous-reserve-gap (11-buyer triangular instance)

context: knowledgeWork subagent (fresh context)

Scope: I worked only from `claim/` (CLAIM.md, instance.json, PROOF.md, REPRODUCE.md, SCOUT.md, certify.py). I wrote my own checker
before opening certify.py, then compared the two. I also checked public arXiv pages for the literature condition.
sha256(instance.json) = a5970952af7a980277977c09e58c54404441041ddd3c3492ac80963297577681

## Definitions quoted

- Distribution (instance.json): "Tri(v,q): CDF (1-q)p/((1-q)p+vq) for p<v, 1 for p>=v. Buyer 0 is Tri(top_v, top_q); buyers 1..10 are
  Tri(v[k], q[k]) (q=1 means a point mass at v)." top_v = 10^12, top_q = 10^-12.
- Criterion (CLAIM.md, verbatim from the bank): "(a) A certified lower bound on OPT. For triangular instances sorted v_1 >= ... >= v_n
  this is JLTX Lemma 1: OPT = sum_i v_i q_i prod_{j<i}(1 - q_j). ... (b) A certified upper bound on AR = sup over all reserves r >= 0
  of the expected second-price revenue with anonymous reserve r. ... (c) The ratio of the two certified bounds is at least 2.1600.
  ... The certified ratio must also be strictly larger than any certified ratio published after JLTX ... Include reserve-zero and
  infinite-reserve endpoint limits when needed."
- Revenue I use for AR(r): the item goes to the highest bidder if X_(1) >= r and they pay max(r, X_(2)), so
  AR(r) = r * P(X_(1) >= r) + integral_r^inf P(X_(2) > t) dt.
- Claimed value: "certified OPT/AR >= 2.16364051271".

## My checker

Code: `../reproduce-checker/check.py`. Run it from `claim/` with
`../venv-checker/bin/python ../reproduce-checker/check.py instance.json 512` (python-flint 0.9.0 in `../venv-checker`).
Saved outputs: `../reproduce-checker/output_prec{256,512,1024}.txt`.

How it works:
- Parses every parameter as an exact Fraction. Asserts V > v_1 > ... > v_10 > 0, 0 < q < 1 for every buyer except the last, and q_10 = 1.
- OPT is computed in exact rationals by the formula above (buyers sorted by v; buyer 0 first).
- AR(v_k), method 1 (my own exact partial fractions): on each gap (v_g, v_{g-1}) the active buyers have F_i = t/(t+c_i), c_i = v_i q_i/(1-q_i).
  I build S2 = N/D exactly, with D = prod(t+c_i) and N = D - t^a - (sum c_i) t^(a-1), as Fraction polynomials. I assert deg N <= a-2,
  get exact rational residues R_j = N(-c_j)/D'(-c_j), assert sum R_j = 0, and check the partial-fraction identity exactly at t = 7/3.
  Then integral = sum_j R_j log((hi+c_j)/(lo+c_j)), with each log evaluated in arb from an exact rational. The reserve term is
  v_k (1 - prod_{i<k} v_k/(v_k+c_i) * (1-q_k)), computed exactly.
- AR(v_k), method 2: rigorous quadrature of S2 with flint acb.integral, written from the definition rather than the closed form.
- Endpoints: AR(r) = 0 for r > V; AR(V) = VQ; AR(0) by exact residues on (0, v_m) plus the integral above v_m.
- Sanity check only: AR(r) at 7 interior points of every gap (v_k, v_{k-1}), k = 1..10 (gap 1 capped at 3). They must increase strictly.
  This is a spot check. The every-reserve claim rests on the proof I re-derived below, not on this sample.
- Ratio = OPT_exact / (exact upper endpoint of the largest AR ball), compared against 2.16364051271 and 2.16.

## Exact numbers my checker printed (prec 512; prec 256 and 1024 print byte-identical output; two 512-bit runs are byte-identical)

```
n buyers = 11
OPT exact (rational, denom digits=159)
OPT ~ [2.16364051271069217201974628919 +/- 2.93e-30]
AR(v_0=1000000000000.0): residues 1.000000000000000000000000 | quad 1.000000000000000000000000 | overlap=True
AR(v_1=1.93541188376636): residues [1.000000000000318274459537 +/- 4.41e-25] | quad [1.000000000000318274459537 +/- 4.41e-25] | overlap=True
AR(v_2=1.020747032668781): residues [1.000000000000143589959234 +/- 4.14e-25] | quad [...same...] | overlap=True
AR(v_3=0.766278617570152): residues [1.000000000000116174906456 +/- 4.80e-25] | overlap=True
AR(v_4=0.658818129826585): residues [1.000000000000112908852251 +/- 2.29e-25] | overlap=True
AR(v_5=0.603138165029788): residues [1.000000000000112587272943 +/- 2.41e-25] | overlap=True
AR(v_6=0.570470869533618): residues [1.000000000000112638163572 +/- 3.18e-25] | overlap=True
AR(v_7=0.549627070106851): residues [1.000000000000112734716916 +/- 4.21e-25] | overlap=True
AR(v_8=0.535493728268738): residues [1.000000000000112627690725 +/- 1.69e-25] | overlap=True
AR(v_9=0.525427176867186): residues [1.000000000000112710817568 +/- 2.83e-25] | overlap=True
AR(v_10=0.517893710105234): residues [1.000000000000112517443809 +/- 4.86e-25] | overlap=True
AR(0) = [0.9999999996425837839630296 +/- 4.32e-26]
AR(r>V) = 0
monotonicity spot-check violations: 0
AR_r(v_k) cross-check vs AR_at_vk: True
argmax k = 1
max AR upper end = [1.00000000000031827445953744030 +/- 3.61e-30]
ratio ball OPT/ARmax_up = [2.16364051271000354050493020258 +/- 1.87e-30]
ratio >= 2.16364051271 certified: True
ratio >= 2.1600 certified: True
```
(Full lines are in `../reproduce-checker/output_prec512.txt`. In every row the quad ball matches the residue ball digit for digit.
The printed "+/- e-25" radii are only decimal-printing rounding; the true arb radii are about 1e-154 at 512 bits.)

## Comparison with the author's certify.py (read after my checker was written)

`../venv-checker/bin/python certify.py instance.json 768` printed: OPT exact = 1690344150555...713 / 78125 * 10^... ~ 2.163640512710692;
AR(v_1..v_10) by both methods, each with overlap=True; AR(V) = 1; `max AR upper bound: [1.000000000000318274459537 +/- 4.41e-25]`;
`certified ratio OPT/AR >= [2.163640512710003540504930 +/- 2.03e-25]`; `CERT_OK`. Every value agrees with my independent checker
to all printed digits. The author's method A uses a different closed form (A_j + C B_j coefficients in arb). Mine uses exact rational
residues. They agree.

## Re-derivation of PROOF.md

- Regularity: on [0, v), f = c/(p+c)^2 and 1-F = c/(p+c), so phi(p) = p - (p+c) = -c, a constant. In quantile space the revenue curve is
  the triangle (0,0), (q, vq), (1,0), which is concave, so the distribution is regular. Tri(v,1) is a point mass (q in [0,1] is allowed
  in the JLTX/JLQTX definition of Tri). Verified.
- (a) OPT >= SPM: offer prices V, v_1, ..., v_10 in order. Buyer i accepts iff its value is at the atom (probability q_i). Revenue is
  exactly the formula, and SPM is a feasible truthful mechanism, so OPT >= SPM. JLTX Lemma 1 gives equality, but only the inequality
  is needed. Verified, exactly in rationals.
- (b1) r > V: AR = 0. r = V: AR = V*Q = 1. On (v_1, V) only buyer 0 can reach r, and the integral is 0 (no second bidder above v_1),
  so AR = r c0/(r+c0). This is increasing with sup V c0/(V+c0) = VQ = 1. Verified.
- (b2) On an open gap with active set A (every other buyer surely below r): AR' = 1 - prod F - r (prod F)' - S2(r)
  = sum_i (1-F_i) prod_{j!=i} F_j - r prod F sum_i F_i'/F_i. With (1-F_i)/F_i = c_i/r and F_i'/F_i = c_i/(r(r+c_i)), this equals
  prod F * sum_i [c_i/r - c_i/(r+c_i)] = prod F * sum_i c_i^2/(r(r+c_i)) > 0. Verified algebraically (|A| >= 1, all c_i > 0).
- (b3) On (0, v_m) the point-mass buyer m is surely >= r, so P(X_(1) >= r) = 1 and S2(t) = 1 - prod_{i!=m} F_i(t), giving
  AR' = 1 - S2(r) = prod_{i!=m} F_i(r) > 0. As r -> 0+, r P -> 0 and the integral is continuous, so AR(0) = int_0^inf S2.
  Numerically AR(0) = 0.99999999964... < AR(v_10). Verified.
- (b4) Left-continuity at v_k: {X_(1) >= r} decreases to {X_(1) >= v_k} as r increases to v_k, so continuity from above gives
  P -> P(X_(1) >= v_k); the integral is continuous in r. Verified. So the supremum over each gap equals the value at its right
  endpoint, and sup_{r>=0} AR = max(VQ, max_k AR(v_k)) = AR(v_1) = 1.000000000000318274459537... Every reserve is covered by
  this proof: r = 0, each open gap, each v_k, (v_1, V), V, and r > V (r -> infinity gives 0).
- Closed form of AR(v_k): P(X_(1) >= v_k) = 1 - prod_{i<k} F_i(v_k) * (1-q_k), because buyers j > k are surely below v_k.
  The gap integrals use active sets {0..g-1} on (v_g, v_{g-1}). Matches my implementation.

## Literature condition

The Feng and Jin abstract/intro (arXiv 2411.03583, fetched 2026-11-30) still states the regular-buyer bound C in [0.3817, 0.4630].
0.4630 is about 1/2.1598, which is the JLTX instance. A web search turned up no published certified OPT/AR above JLTX's 2.1596.
The claimed 1/2.16364 = 0.46219 is below 0.4630. This is a literature spot check, not an exhaustive survey. SCOUT.md's PR #811 value
(2.16310706, unmerged) is below the claimed ratio anyway.

## Discrepancies

- None in the mathematics or the numbers. OPT, all 11 AR values, the max, and the ratio match between my checker and certify.py to all
  printed digits, and the output is deterministic across precisions 256, 512, 768 (author) and 1024.
- Cosmetic: certify.py contains a dead function `ar_values` with off-by-one indexing. It is never called; `main` uses `ar_values_fixed`.
  No effect on the result.
- Cosmetic: the JLTX Tri CDF is written with p in [0, v] (giving F(v) = 1-q), while instance.json uses p < v. This changes nothing,
  because the atom at v is handled correctly in both codes.
- The margin over the claimed value is small: certified lower end 2.1636405127100035405 vs claimed 2.16364051271, a gap of about
  3.5e-15, which is still about 10^15 times the ball radii (1e-30 or tighter). The margin over the bank threshold 2.1600
  is about 3.6e-3.

pass: true

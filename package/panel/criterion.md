# Criterion review: myerson-vs-anonymous-reserve-gap

context: knowledgeWork subagent (fresh context)

Materials read: claim/CLAIM.md, claim/PROOF.md, claim/REPRODUCE.md, claim/SCOUT.md, claim/instance.json, claim/certify.py;
public pages arXiv:1804.00480 (JLTX) and arXiv:2411.03583 (Feng-Jin), plus web searches for later OPT/AR lower bounds.
Checks run: claim/certify.py with python-flint 0.9.0 at 768 and 256 bits; my own independent mpmath (60 digits)
recomputation of OPT and every AR(v_k) by direct numerical quadrature of P(X_(2) > t), plus a 1000-point reserve grid scan;
and a 4-million-sample Monte Carlo simulation of the second-price auction with anonymous reserve at r = 0, 0.3, each v_k, 1.5, and 3.

## Clause by clause

1. **n >= 2 independent buyers.** 11 independent buyers: buyer 0 = Tri(10^12, 10^-12) and buyers 1..10 = Tri(v_k, q_k). Met.

2. **Triangular Tri(v_i, q_i), rational parameters.** All v_k, q_k are finite decimal strings (exact rationals). top_v = 10^12 and
   top_q = 1/10^12 are exact rationals. The CDF used, (1-q)p/((1-q)p+vq) on [0,v) and 1 for p >= v, is JLTX's definition word for word.
   JLTX allows q in [0,1], so the last buyer's q_10 = 1 (a point mass at 0.517893710105234) is a legal Tri(v,1). Met.

3. **Regularity.** On [0,v) the virtual value is the constant -c, and the quantile revenue curve is the concave triangle. This is the
   standard fact that triangular distributions are regular (Alaei et al.; JLTX). A point mass is the degenerate regular case. Met.

4. **Tri(inf) / huge finite buyer.** The instance contains no Tri(inf). Buyer 0 is a genuine finite triangular distribution with V > v_1,
   so no limit or "infinity times zero" issue comes up. The JLTX lemma hypotheses (finite triangular instance, sorted
   V > v_1 > ... > v_10 > 0) hold exactly, with strict inequalities that certify.py asserts. The finite buyer contributes exactly
   V*Q = 1 to OPT, and AR at r = V is exactly 1. The huge buyer does not stand in for a limit: it is the actual object. Met.

5. **(a) Certified OPT lower bound.** OPT >= SPM with prices V, v_1, ..., v_10 posted in that order. This is a valid truthful mechanism,
   so the inequality needs no lemma. It also equals JLTX Lemma 1's sum v_i q_i prod_{j<i}(1-q_j) under the sorting assumption, which holds.
   The value was computed exactly in rationals: about 2.163640512710692. My mpmath run agrees to all digits. Met.

6. **(b) Certified AR upper bound over all r >= 0.** PROOF.md does not just cite JLTX Lemma 9 but re-derives it for this instance:
   - r > V gives 0, and r = V gives V*Q = 1.
   - On (v_1, V), AR(r) = r*c0/(r+c0) increases toward V*Q.
   - On each open gap, AR'(r) = prod F * sum c_i^2/(r(r+c_i)) > 0. I re-derived this.
   - On (0, v_m), AR' = prod_{i != m} F_i > 0, and r = 0 is the limit from the right.
   - AR is left-continuous at each v_k.
   - So sup_r AR = max(V*Q, max_k AR(v_k)).

   The closed form for AR(v_k) is r*P(X_(1) >= r) + integral of P(X_(2) > t) over (r, infinity). The active sets and left-limit factors
   in certify.py (ar_values_fixed) index correctly, and P(X_(2) > t) = 0 above v_1. Both arb methods were checked:
   - Method A uses partial fractions over distinct c's.
   - Method B uses rigorous acb.integral of a rational integrand with poles at -c < 0, so it is meromorphic with no branch cut.

   The two methods overlap on every AR(v_k). The certified max upper end is 1.000000000000318274459537, at r = v_1.
   The reserve-zero and infinite-reserve endpoints are both covered.

   Independent checks agree:
   - mpmath quadrature matches every AR(v_k) to more than 20 digits.
   - The grid scan finds nothing above the certified maximum.
   - Monte Carlo gives AR ≈ 0.99993–0.99998 (SE ≈ 2e-4) at r = 0, 0.3 and every v_k. It gives 0.9344 at r = 1.5 and 0.7501 at r = 3,
     matching r*c0/(r+c0) above v_1.

   Met.

7. **(c) Ratio >= 2.1600.** The certified lower end is 2.163640512710003540504930 (ball radius about 2e-25). It is at least 2.1600 by a
   margin of about 3.6e-3, so rounding does not decide the claim. The same digits come out at 256 bits. Met.

8. **Strictly larger than any certified ratio published after JLTX.**
   - JLTX Theorem 3 gives about 2.1596 (four buyers).
   - Feng-Jin (arXiv:2411.03583, v1 only) still quote the bound 0.4630, which is about 1/2.1598, i.e. the JLTX bound.
   - The 2021 multi-unit paper (arXiv:2102.07454) says the bound remains about 2.15.
   - My searches found no published certified OPT/AR lower bound at or above 2.16364.

   This is "none found" rather than a proof that nothing exists, but nothing contradicts the claim. Met on the evidence available.

9. **Unmerged pull requests are not bars.** The 2.16310706 in open PR #811 does not count as a bar, and the claim beats it anyway. No issue.

## Hidden quantifiers and null models
- The claimed "AR = best reserve over all r >= 0" really is proved for all reserves, not just a grid or the v_k.
  The monotonicity argument is self-contained.
- No stretched definitions: the distribution definition is JLTX's own, a point mass is allowed (q = 1), and the top buyer is finite.
- Null model: Monte Carlo of the actual auction confirms AR ≈ 1 independently of the S2 identity. A ratio of 2.1636 also sits
  inside the known window [2.1596, C* ≈ 2.62], and it fits JLTX's conjecture that more buyers raise the ratio.
- Rigor caveat: rigor rests on python-flint/arb ball arithmetic. It was cross-checked by two arb methods plus an independent
  high-precision mpmath run.

confirmed_scope: The explicit 11-buyer regular instance in claim/instance.json, made of finite triangular distributions with exact rational parameters (buyer 0 Tri(10^12, 10^-12), buyers 1-10 Tri(v_k, q_k) with q_10 = 1), has exact Myerson revenue about 2.163640512710692 and second-price anonymous-reserve revenue certified at most 1.000000000000318274459537 over all reserves r >= 0, so its certified OPT/AR is at least 2.1636405127100035, which exceeds 2.1600, the JLTX ratio of about 2.1596, and every later published certified ratio I could find.

pass: true

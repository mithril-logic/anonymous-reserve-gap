# Certificate argument

Notation. Buyer 0 is Tri(V, Q) with V = 10^12, Q = 10^-12; buyers k = 1..m (m = 10) are Tri(v_k, q_k) with
V > v_1 > v_2 > ... > v_m > 0, 0 < q_k < 1 for k < m and q_m = 1 (point mass at v_m). For q < 1 write c = v q / (1 - q); then
F(p) = (1-q)p / ((1-q)p + v q) = p / (p + c) for 0 <= p < v, F(p) = 1 for p >= v, with an atom of mass q at v (F(v^-) = 1 - q).
Write c_0 = V Q / (1 - Q) and c_k for buyer k.

Regularity. On [0, v) the density is f = c/(p+c)^2 and the virtual value is p - (1-F)/f = p - (p + c) = -c, constant;
the revenue curve in quantile space is the triangle (0,0), (q, vq), (1,0), which is concave. So each Tri(v,q) is regular
(as in JLTX); the point mass is the degenerate regular case.

(a) OPT. Sequential posted pricing at prices V, v_1, ..., v_m in that order sells to the first buyer whose value is at its
atom, so OPT >= SPM = V Q + sum_{k>=1} v_k q_k (1-Q) prod_{1<=j<k} (1-q_j). JLTX Lemma 1 says this is equal to OPT for
triangular instances; for the lower bound only the inequality is needed. `certify.py` computes it exactly in rationals.

(b) AR over every reserve. AR(r) = r P(X_(1) >= r) + integral_r^inf P(X_(2) > t) dt (the winner pays max(r, X_(2)) when X_(1) >= r).
1. r > V: nobody reaches r, AR = 0. r = V: AR = V Q (= 1 here). r in (v_1, V): only buyer 0 can reach r, AR(r) = r c_0/(r+c_0),
   increasing in r, below V c_0/(V + c_0) = V Q.
2. r in an open gap (v_{k+1}, v_k) (1 <= k < m), or (v_1, V) for buyer 0 alone: the buyers whose support reaches above r form
   a set A, each with continuous CDF F_i(t) = t/(t+c_i) near r, and every other buyer is below r surely. Then
   P(X_(1) >= r) = 1 - prod_A F_i(r) and d/dr integral_r^inf S2 = -S2(r), with S2 = 1 - prod F - sum_i (1-F_i) prod_{j != i} F_j. So
   AR'(r) = sum_i (1-F_i) prod_{j != i} F_j - r (prod F) sum_i F_i'/F_i = prod F * [ sum_i c_i/r - sum_i c_i/(r + c_i) ]
          = prod F * sum_i c_i^2 / (r (r + c_i)) > 0.
   AR is strictly increasing on every open gap.
3. r in (0, v_m): buyer m (point mass) is above r surely, so P(X_(1) >= r) = 1, AR(r) = r + integral_r^inf S2 and S2(t) on (0, v_m)
   equals 1 - prod_{i != m} F_i(t); hence AR'(r) = prod_{i != m} F_i(r) > 0. At r = 0, AR(0) = lim_{r -> 0+} AR(r) (r P -> 0, integral continuous).
4. Left continuity at each v_k: {X_(1) >= r} decreases to {X_(1) >= v_k} as r increases to v_k, so P(X_(1) >= r) -> P(X_(1) >= v_k);
   the integral is continuous in r. So AR(v_k^-) = AR(v_k).
Hence sup_{r >= 0} AR(r) = max(V Q, max_k AR(v_k)). This is JLTX Lemma 9 for this finite triangular instance, re-derived here.

AR(v_k) in closed form. On a gap with active scales c_0..c_{a-1} (all finite, distinct), with C = sum c_i,
S2(t) = 1 - prod t/(t+c_i) - C t^(a-1)/prod(t+c_i) = - sum_j (A_j + C B_j)/(t + c_j), where
A_j = (-c_j)^a / prod_{i != j}(c_i - c_j), B_j = (-c_j)^(a-1) / prod_{i != j}(c_i - c_j);
so integral_a^b S2 = - sum_j (A_j + C B_j) log((b + c_j)/(a + c_j)).
AR(v_k) = v_k (1 - prod_{i<k} F_i(v_k) * (1 - q_k)) + sum of the gap integrals from v_k up to v_1 (for q_m = 1 the factor (1 - q_m) is 0).
`certify.py` evaluates this in arb ball arithmetic (method A) and, independently, by rigorous quadrature of S2 with
flint acb.integral (method B), and takes the smaller upper end of the two balls.

(c) Ratio = OPT_exact / max(V Q, max_k AR(v_k)_upper), printed as a ball; its lower end is the certified bound.

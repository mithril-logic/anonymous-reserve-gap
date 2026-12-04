# PREREG (frozen 2026-11-30T13:45:20Z)

target: myerson-vs-anonymous-reserve-gap

## Criterion (verbatim from bank)
An explicit instance of n >= 2 independent buyers with regular distributions, plus a certificate that a skeptic re-runs with interval or exact arithmetic, showing certified OPT/AR >= 2.1600 (higher is better). The distributions must be triangular Tri(v_i, q_i) with rational parameters (Tri(inf) allowed), or other closed-form distributions accompanied by a written regularity proof. The certificate has three parts. (a) A certified lower bound on OPT. For triangular instances sorted v_1 >= ... >= v_n this is JLTX Lemma 1: OPT = sum_i v_i q_i prod_{j<i}(1 - q_j). Otherwise use Myerson's formula with interval-certified integrals. (b) A certified upper bound on AR = sup over all reserves r >= 0 of the expected second-price revenue with anonymous reserve r. For triangular instances, JLTX Lemma 9 puts the supremum at some r = v_i, so it suffices to bound every AR(v_i) (closed-form antiderivatives or interval quadrature). For non-triangular instances, give an explicit argument covering all r. (c) The ratio of the two certified bounds is at least 2.1600. That threshold sits above JLTX's rounded 2.1596, so rounding cannot decide a claim. The certified ratio must also be strictly larger than any certified ratio published after JLTX; re-check arXiv before claiming. Handle Tri(inf) through its exact limiting CDF and revenue contribution, not an undefined product of infinity and zero. Apply the finite-reserve lemma only when its hypotheses cover the proposed limiting instance; otherwise certify every reserve. Include reserve-zero and infinite-reserve endpoint limits when needed. Values in unmerged pull requests are not bars.

Partial win p1 (verbatim): The same certificate (certified OPT/AR >= 2.1600) for an instance whose distributions are quasi-regular in the sense of Feng-Jin (arXiv 2411.03583) but not all regular. This improves the upper end 0.4630 of the open quasi-regular interval AR/OPT in [0.2770, 0.4630] (Feng-Jin Result 3); that end is currently inherited from JLTX's regular instance.


## Statistic and checker
- Statistic: certified ratio = OPT_lower / AR_upper, where OPT is exact rational (JLTX Lemma 1, Tri(inf) contributes 1) and
  AR_upper = max(1, max_k AR(v_k) upper ball end), AR(v_k) via closed-form partial-fraction antiderivatives evaluated in
  python-flint arb ball arithmetic (>= 256 bits); cross-checked by a second method (rigorous acb.integral quadrature).
- Every-reserve coverage: our own derivative proof (AR'(r) = prod_i F_i(r) * sum_i c_i^2/(r(r+c_i)) > 0 on each open gap
  between cut-offs, left-continuity at each v_k, AR(r) = r/(r+1) < 1 above v_1), recorded in the claim; JLTX Lemma 9 as corroboration.
- Thresholds: full criterion needs certified ratio >= 2.1600. For this run to call a result new we additionally require it
  to be strictly greater than 2.16310706 (PR #811 certified, filed 2026-10-28) and we report it against 2.163604 (PR #811's
  uncertified float note).
- Known positive / negative calibration: JLTX 3-buyer (2.1361) and HR 2-buyer (2.0) must reproduce.

## Null design
null_test: not needed because the claim is an explicit object checked by a deterministic exact/ball-arithmetic checker against a table value (no search statistic, no chance baseline).

## Honest note
Exploratory float optimisation of the equalisation chain (attempts/optimizer, scale.out, gen_run.out) ran before this file
was written (13:35-13:45Z). Those are float numbers, not claims; every claimed number will come from the certifier written after this freeze.

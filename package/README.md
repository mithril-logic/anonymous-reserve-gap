# Myerson vs. anonymous reserve: an 11-buyer regular instance with certified OPT/AR >= 2.16364051271

## What

The explicit 11-buyer regular instance in claim/instance.json, made of finite triangular distributions with exact rational parameters (buyer 0 Tri(10^12, 10^-12), buyers 1-10 Tri(v_k, q_k) with q_10 = 1), has exact Myerson revenue about 2.163640512710692 and second-price anonymous-reserve revenue certified at most 1.000000000000318274459537 over all reserves r >= 0, so its certified OPT/AR is at least 2.1636405127100035, which exceeds 2.1600, the JLTX ratio of about 2.1596, and every later published certified ratio I could find.

Plain words: selling one item to independent buyers with regular value distributions, the optimal (Myerson) auction can earn
at least 2.16364 times what the second-price auction with the best anonymous reserve earns. The previous published bound is
about 2.1596 (Jin, Lu, Tang and Xiao, Theorem 3), which refuted Hartline and Roughgarden's conjectured 2. The upper bound is still C* ~ 2.62.

The instance is **seeded from JLTX's equalisation construction**: Tri(inf) (here the finite stand-in Tri(10^12, 10^-12)) on top,
then triangular buyers whose atoms are tuned so that AR(v_k) = 1 at every cut-off, with a point mass last. We carry that recursion to
10 finite buyers and optimise the cut-offs. Along the way, the chain's value converges fast to about 2.1636405
(5 buyers 2.163198955, 6 buyers 2.163604054, 8 buyers 2.163640385, 11 buyers 2.163640512712; float, see how-we-built-it/logs/).

## Check it yourself

From this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library only, well under a second on a laptop. The checker computes OPT exactly
in rationals, every AR(v_k) as exact rational partial fractions plus rigorously bounded logarithms (integer interval arithmetic),
and takes the sup over all reserves from the monotonicity argument in verify-it-yourself/PROOF.md. Real output: verify-it-yourself/RECEIPTS.md.
An arb-based second certificate (python-flint) is in how-we-built-it/code/certify.py.

## Compared to

| Source | Cell | Value | URL | UTC fetch time |
|---|---|---|---|---|
| Jin, Lu, Tang, Xiao, arXiv:1804.00480 v2, Theorem 3 (four buyers, numerical) | OPT/AR lower bound, regular | about 2.1596 | https://arxiv.org/abs/1804.00480 | 2026-11-30T14:21:21Z (PDF, NOVELTY skeptic) |
| Feng and Jin, arXiv:2411.03583 v1 (status source; AR/OPT in [0.3817, 0.4630], the 0.4630 end from JLTX) | same | 1/0.4630 | https://arxiv.org/abs/2411.03583 | 2026-11-30T14:20:26Z |
| Best trivial edit of JLTX's 4-buyer object (polish, deletion, restriction) | same | about 2.159606 | (panel/novelty.md) | n/a |
| Open, unmerged V3R1T4S PR #811 (5 buyers), stated certified value | same | 2.16310706 | https://github.com/elder-plinius/V3R1T4S/pull/811 | 2026-11-30T14:20:45Z |
| PR #811 instance recomputed here, including the infinite-reserve limit AR -> 1 | same | 2.16309683 | how-we-built-it/logs/pr811_cert.out | n/a |
| PR #811 HOW_WE_FOUND_IT, uncertified 6-buyer float | same | about 2.163604 | (same PR) | 2026-11-30T14:20:45Z |

On PR #811, neutrally: its 5-buyer instance clears the 2.16 bar. Its text gives 2.16310706, which is OPT divided by the largest AR(v_k).
Its top buyer is Tri(inf), and AR(r) tends to 1 as r -> infinity, so when that endpoint limit is included the ratio for the same instance is
2.16309683 (our recomputation). Both figures are below this package's 2.1636405127. Unmerged pull-request values are not bars for this target;
the PR is credited as earlier public work on the same construction.

## Not claimed

- Not the true value of the OPT/AR constant (open; between about 2.16364 and C* ~ 2.62).
- Not a proof that the equalised chain's limit (about 2.1636405, float) is the supremum over triangular instances, or that triangular instances are the worst case (JLTX's conjecture). Our local searches over bent revenue curves (up to 6 buyers, 3-4 linear pieces) and random-start triangular searches found nothing better; that is evidence, not proof.
- Not a separate claim for the Tri(inf) version (it certifies at 2.1636405127118558, how-we-built-it/logs/), nor for partial win p1 (quasi-regular).
- "Strictly larger than any certified ratio published after JLTX" rests on literature and repository searches (panel/novelty.md), which cannot prove absence.

## Credits

- **Yaonan Jin, Pinyan Lu, Zhihao Gavin Tang, Tao Xiao**, "Tight Revenue Gaps among Simple Mechanisms", arXiv:1804.00480 (SODA 2019, SICOMP 2020): the triangular distributions, Lemmas 1 and 9, the equalisation construction this instance is seeded from, and the 2.1596 record.
- **Jason Hartline and Tim Roughgarden** (EC 2009): the question and the 2-buyer instance (ratio 2).
- **Yaonan Jin, Pinyan Lu, Qi Qi, Zhihao Gavin Tang, Tao Xiao**, arXiv:1811.00763: the C* ~ 2.62 upper bound.
- **Yiding Feng and Yaonan Jin**, arXiv:2411.03583: the current statement of the open interval (bank status source).
- **zerbytheboss (PR #811, V3R1T4S)**: earlier public 5-buyer certificate (stated 2.16310706) and a 6-buyer float figure (about 2.163604) for the same construction.
- **python-flint / Arb** (https://flintlib.org): ball arithmetic used in the search-side certificate.

# Myerson vs. anonymous reserve: a certified OPT/AR ≥ 2.16364 on an 11-buyer regular instance

**Author:** lordmaster (mithril-logic)

## Result

Take one item and independent buyers with regular value distributions. The optimal (Myerson) auction can earn more
than the second-price auction with the best anonymous reserve. The explicit instance in
[`package/object/instance.json`](package/object/instance.json) has 11 buyers with finite triangular value
distributions and exact rational parameters. For it:

> **OPT / AR ≥ 2.1636405127100035**

- OPT, the Myerson revenue, is about 2.163640512710692 (exact rational arithmetic).
- AR, the best second-price anonymous-reserve revenue over all reserves r ≥ 0, is certified at most
  1.000000000000318274459537.

For comparison, the ratio in Theorem 3 of Jin, Lu, Tang and Xiao (JLTX, arXiv:1804.00480 v2) is about **2.1596**
(four buyers, numerical). The status of the open interval is taken from Feng and Jin (arXiv:2411.03583).

**This extends JLTX's construction; it is not a new idea.** The instance is seeded from JLTX's equalisation chain:
a Tri(∞) buyer on top (here the finite stand-in Tri(10¹², 10⁻¹²)), then triangular buyers whose atoms are tuned so
that AR(v_k) = 1 at every cut-off, and a point mass last. We carry that recursion to 10 finite buyers and optimise
the cut-offs. The chain's value converges quickly (float: 5 buyers 2.163198955, 6 buyers 2.163604054, 8 buyers
2.163640385, 11 buyers 2.163640512712).

## Check it yourself (Python 3, standard library only)

```sh
git clone https://github.com/mithril-logic/anonymous-reserve-gap && cd anonymous-reserve-gap
sh package/verify-it-yourself/run_checks.sh      # last line: PASS (well under a second)
```

The checker computes OPT exactly in rationals, every AR(v_k) as exact rational partial fractions plus rigorously
bounded logarithms (integer interval arithmetic), and takes the supremum over all reserves from the monotonicity
argument in [`package/verify-it-yourself/PROOF.md`](package/verify-it-yourself/PROOF.md). Its output is recorded in
[`package/verify-it-yourself/RECEIPTS.md`](package/verify-it-yourself/RECEIPTS.md). A second, independent
certificate with ball arithmetic (python-flint) is in `package/how-we-built-it/code/certify.py`. The kit's own packaging
checker also prints `CHECK_RUN: PASS` on this package.

## Not claimed

- Not the true value of the OPT/AR constant. It is open, between about 2.16364 and the upper bound C* ≈ 2.62.
- Not a proof that the chain's limit (about 2.1636405, float) is the supremum over triangular instances, or that
  triangular instances are the worst case (JLTX's conjecture). Local searches over bent revenue curves and
  random-start triangular searches found nothing better; that is evidence, not proof.
- "Larger than any certified ratio published after JLTX" rests on literature and repository searches, which cannot
  prove absence.

## Related public work

The open V3R1T4S pull request #811 (https://github.com/elder-plinius/V3R1T4S/pull/811, author HindsightWise)
earlier published a 5-buyer certificate on the same construction. Its stated value is 2.16310706; recomputed with the
infinite-reserve limit AR → 1 included, that instance gives 2.16309683 (`package/how-we-built-it/logs/pr811_cert.out`).
Its text also mentions an uncertified 6-buyer float of about 2.163604. Both stated figures are below the 2.16364
here. We credit that PR as earlier public work on the same construction.

## Independent checks

The result went through three separate fresh-context AI review sessions (reproduction, novelty and literature,
criterion), each of which passed; two of them wrote their own checkers. No human referee has checked it yet. Panel files
are in `package/panel/`.

## Layout

`package/` is the submission package in the format required by the V3R1T4S kit (`README.md`, `object/`,
`verify-it-yourself/`, `how-we-built-it/`, `panel/`, `the-record-we-beat/`, `SHA256SUMS`), unchanged.

## Citation

See `CITATION.cff`. A DOI is minted by Zenodo for each release (added here after the release exists).

## License

Code (`package/verify-it-yourself/`, `package/how-we-built-it/code/`, scripts): MIT, see `LICENSE`. Text and data
(`*.md`, `package/object/`, logs): CC BY 4.0, see `LICENSE-CC-BY-4.0.txt`.

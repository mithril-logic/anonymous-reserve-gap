# Novelty review: myerson-vs-anonymous-reserve-gap (claim/)

context: knowledgeWork subagent (fresh context)

Inputs read: claim/CLAIM.md, claim/PROOF.md, claim/REPRODUCE.md, claim/SCOUT.md, claim/instance.json, claim/certify.py; public web; GitHub repo elder-plinius/V3R1T4S (read-only via gh/raw). Nothing was posted, commented, starred or forked.

## Status source (fetched once, no retries)
- URL: https://arxiv.org/abs/2411.03583 (status_source in claim/CLAIM.md)
- Time: 2026-11-30T14:20:26Z (UTC); HTTP 200; sha256 676f48d96ba7d09d9a504c8c13fcf529b5f257b623be695149f0123fbeeec43f (identical to the hash in claim/SCOUT.md, so the page is unchanged since the scout).
- Value quoted: "Submission history ... [v1] Wed, 6 Nov 2024 00:48:20 UTC (478 KB)" - v1 only, no newer version. The abstract cites JLTX20 among results generalized; it states no new OPT/AR lower bound. Per the bank text (below), Feng-Jin's regular interval AR/OPT in [0.3817, 0.4630] takes its 0.4630 end from JLTX Theorem 3 (= 1/2.1596). The status page shows no improvement over 2.1596.

## Other URLs fetched (UTC)
- 2026-11-30T14:20:35Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/TROPHY_CASE.md (HTTP 200, 31306 bytes): no entry matching myerson / anonymous / reserve / JLTX / auction / revenue.
- 2026-11-30T14:20:35Z https://api.github.com/repos/elder-plinius/V3R1T4S/contents/known-knowns (74 dirs) plus the full main tree via the API (10675 paths): no known-knowns/myerson-vs-anonymous-reserve-gap entry. The only match is the bank card known-unknowns/graphs-games-automata/myerson-vs-anonymous-reserve-gap.md, which says "open as of 2026-10-25" and cites JLTX 2.1596 as the record (bar 2.1600; "Values in unmerged pull requests are not bars").
- 2026-11-30T14:20:45Z GitHub API: PR #811 (OPEN, unmerged, created 2026-10-28T19:32:50Z, HindsightWise, head f08dac61eb2d...). Value quoted: "Verified exact rational OPT: 108154841521/50000000000 (approx 2.16309683) ... Verified max AR = 0.99999527 ... Verified certified ratio OPT/AR = 2.16310706". The instance is Tri(inf) + Tri(1.9309,.2682), Tri(1.0153,.5344), Tri(0.7575,.7410), Tri(0.6450,1), so 5 buyers. Its HOW_WE_FOUND_IT.md also says, uncertified: "The ratio peaks at n=6 with OPT ~ 2.163604". The PR has no comments or reviews.
- 2026-11-30T14:23:03Z GitHub API: all 1249 PRs (open and closed) checked by title. The only ones on this target are #811 (open claim) and #682 (closed bank PR that added the target). The repo has no releases. GitHub code search returned HTTP 503 (not retried).
- 2026-11-30T14:21:21Z https://arxiv.org/pdf/1804.00480v2 (HTTP 200). Value quoted, Theorem 3: "a three-buyer instance ... giving a ratio of 2.1361, and a four-buyer triangular instance ... giving a ratio of 2.1596", with Tri(inf), Tri(1.8512,0.2918), Tri(0.9700,0.6138), Tri(0.7231,1.0000), and "AR(v_i) ~ 1.0000 ... Details are omitted". The introduction says "we conjecture that the tight ratio is reached by an instance with infinite number of buyers".
- 2026-11-30 (~14:22Z) web searches (literature and code, last 24 months). I found no paper, preprint or repository reporting an OPT/AR lower bound above 2.1596 for independent regular buyers. arXiv:2102.07454 (v3 2022) still lists "LB ~ 2.15" for single-item asymmetric regular and says the tight ratio "is still unknown". Feng-Jin 2411.03583 inherits 0.4630 from JLTX.

## The object
The object has 11 buyers: Tri(10^12, 10^-12) (a finite stand-in for Tri(inf), with V*Q = 1 exactly), then 10 finite triangular buyers v = 1.93541 > ... > 0.51789, with the last one a point mass.
I re-ran claim/certify.py (python-flint 0.9.0, 768 bits). The two methods overlap on every AR(v_k), every AR(v_k) = 1.0000000000001..1.0000000000003, max AR upper = 1.000000000000318274459537, OPT exact ~ 2.163640512710692, and the certified ratio is >= 2.163640512710003540504930 (CERT_OK). Re-checking the certificate is the other skeptics' job. I use the number here only for the comparison.

## Comparison
| object | buyers | ratio | status |
|---|---|---|---|
| JLTX Thm 3 (published) | 4 | ~2.1596 (numerical) | published record |
| Best polish of JLTX's 4-buyer family (my run, below) | 4 | 2.159605607 | what trivial edits of JLTX give |
| PR #811 (unmerged) | 5 | certified >= 2.16310706 | not a bar per bank; claim beats it anyway |
| PR #811 text, n=6 (uncertified, numerical) | 6 | ~2.163604 | claim beats it anyway |
| Claim | 11 | certified >= 2.1636405127100 | |

Margins: +0.00404 over JLTX 2.1596; +0.000533 over PR #811's certified 2.16310706; +3.6e-5 over PR #811's uncertified n=6 figure 2.163604. Every comparison is a strict inequality, not a tie.

## Trivial-edit / seeding analysis (JLTX arXiv:1804.00480)
I ran an independent float re-implementation of JLTX's equalisation family. Tri(inf) is the top buyer, each finite buyer's q_k is set so that AR(v_k) = 1, and the last buyer is a point mass with v_m + integral = 1. I then optimised over the free v's (Nelder-Mead, warm-started). Results:
- 3 buyers: 2.136077, which reproduces JLTX's 2.1361 at v1 = 1.5699.
- 4 buyers: 2.159605607, optimum at v = (1.85123, 0.97002, 0.72306), which reproduces JLTX's table. JLTX's 4-buyer instance is already the optimum of its family, so local numerical polish, relabelling, symmetry, deletion of buyers, or restriction/truncation (e.g. Tri(inf) -> Tri(N, 1/N)) cannot beat about 2.159606. Deletion only lowers it, to 2.1361 or 2.
- 5 buyers: 2.163198955 (PR #811's rounded instance, certified at 2.163107, sits just below this).
- 6: 2.163604054. 7: 2.163638128. 8: 2.163640385. 9: 2.163640507. 10 and 11: 2.163640513.
- My 11-buyer optimum v = (1.93541, 1.02075, 0.76628, 0.65882, 0.60314, 0.57047, 0.54963, 0.53549, 0.52543, 0.5179). It matches claim/instance.json to the printed digits.

Conclusion: the claim is JLTX's equalisation construction carried to 10 finite buyers and optimised, with Tri(inf) replaced by the finite Tri(10^12, 10^-12) to keep every parameter rational. So it is seeded from JLTX's method. The seed is named only implicitly: CLAIM.md names JLTX Theorem 3 as the "primary comparison" and PROOF.md cites "as in JLTX" and Lemmas 1 and 9, but neither file states "seeded from JLTX" outright. Minor documentation gap.
- It is not a trivial edit of the published 4-buyer object. It adds 7 buyers with new free parameters, and the listed edits (deletion, restriction, relabelling, symmetry, local polish, alone or combined) of the JLTX instance top out at about 2.159606. The claim beats that by 0.0040.
- Swapping Tri(inf) for Tri(10^12, 10^-12) is itself a restriction-type edit, but it is not where the gain comes from. The whole gain comes from the extra buyers.
- Skeptic's caveat: JLTX conjectured that more buyers help, and the bank card lists "add a fifth, sixth, ... buyer the same way" as its first idea. So this is the expected, low-ingenuity continuation of a published method, not a new idea. The family converges fast (11 buyers improve on 8 by only about 1.3e-7). Even so, no published or repo-known object reaches 2.16364, and the novelty rule asks for strictly beating known objects and what trivial edits give, which holds.

## Verdict
novelty: NEW RECORD (conditional on the certificate being confirmed by the reproduce/criterion skeptics). The claimed certified ratio 2.1636405127 strictly exceeds:
- the published record (JLTX 2.1596);
- every edit-of-JLTX value (about 2.159606);
- the unmerged PR #811 certified 2.16310706, and its uncertified n=6 figure of about 2.163604.

The status source (arXiv 2411.03583, v1 only, unchanged hash) shows no newer value, and I found no newer literature or code. Recommendation for the write-up: state explicitly that the instance is seeded from JLTX's equalisation recursion extended to more buyers, and credit PR #811's n=6 numeric as prior unmerged work.

pass: true

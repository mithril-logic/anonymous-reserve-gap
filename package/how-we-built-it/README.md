# How we built it (commands)

Requirements: python3 with numpy, scipy (search side), python-flint==0.9.0 and mpmath==1.3.0 (certificate and self-check). Run from code/.

1. Calibrate against JLTX Theorem 3: `python calib.py` -> logs/calib.out (2.13607727..., 2.15960561...).
2. Chain optimisation with warm starts, n = 4..20 total buyers: `python chain_scan.py 20` -> chain_scan.json, logs/chain_scan.out.
3. Polish n = 11: `python polish.py 11` (reads chain_scan.json) -> polish.json (logs/polish_n11.json), logs/polish11.out.
4. Round to 15 decimals: `python rationalize.py polish.json 11 instance11.json`; then add "top_v": "1000000000000", "top_q": "1/1000000000000" (finite stand-in for Tri(inf)) -> object/instance.json.
5. Certificate: `python certify.py instance.json 768` -> logs/instance11_finite_cert.out; self-attack `python selfbreak.py instance.json` -> logs/selfbreak_claim.out.
6. Contrarian checks (no gain): `python bend2.py 4 3 1 6`, `python bend2.py 5 3 2 6`, `python bend2.py 6 3 5 3`, `python tri_random.py 4 40 7`; `python gen_run.py 5` (KKT check).
7. PR #811 instance recomputed: logs/pr811_cert.out. JLTX calibration certificates: logs/calib_cert.out.

PREREG.md is the run's frozen pre-registration (null test not needed: an explicit object checked by a deterministic checker).

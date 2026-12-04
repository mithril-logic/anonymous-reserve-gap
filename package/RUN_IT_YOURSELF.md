# Run it yourself

Fresh shell, from this package folder:

    sh verify-it-yourself/run_checks.sh

Expected output: the lines in verify-it-yourself/RECEIPTS.md, ending with `PASS` (Python 3 standard library only).

Second, independent certificate (ball arithmetic):

    python3 -m venv venv && . venv/bin/activate && pip install python-flint==0.9.0
    python how-we-built-it/code/certify.py object/instance.json 768

Expected: `certified ratio OPT/AR >= [2.163640512710003540504930 +/- 2.03e-25]` and `CERT_OK` (how-we-built-it/logs/claim_rerun.out).

Rebuild the object: see how-we-built-it/README.md (float chain optimisation, then rounding to 15 decimals).

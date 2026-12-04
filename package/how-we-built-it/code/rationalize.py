# Round the float chain optimum to 15-decimal rationals (last buyer q = 1) -> instance JSON for certify.py
import json, sys
from fractions import Fraction as Fr
d = json.load(open(sys.argv[1]))[sys.argv[2]]
v = ["%.15f" % x for x in d['v']]; q = ["%.15f" % x for x in d['q'][:-1]] + ["1"]
json.dump({"note": "equalised triangular chain, %s buyers incl. Tri(inf) (CDF p/(p+1)); float optimum OPT %.12f rounded to 15 decimals" % (sys.argv[2], d['opt']),
           "tri_inf_cdf": "p/(p+1)", "v": v, "q": q}, open(sys.argv[3], 'w'), indent=1)
print(open(sys.argv[3]).read())

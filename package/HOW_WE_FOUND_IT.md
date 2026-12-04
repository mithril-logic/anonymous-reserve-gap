# How we found it

contributor text, unverified

The target came from the V3R1T4S bank. JLTX's four-buyer instance is the optimum of its own equalisation family. Their paper conjectures that more buyers help, and an open PR (#811) had a 5-buyer certificate along with a note that the ratio "peaks at n = 6". Adding a buyer can never hurt, so that peak looked like an optimiser stall.

We rebuilt the chain as a float evaluator (48-point Gauss-Legendre per gap) and reproduced JLTX's 2.1361 and 2.1596. We then grew the chain one cut-off at a time, warm-starting BFGS and Nelder-Mead from the previous optimum. The value keeps rising after n = 6, but only slightly: 2.163604 at n = 6, 2.1636404 at n = 8, 2.16364051 at n = 11. SLSQP over free (v, q) returns the chain point with every constraint tight, so the chain is a KKT point among triangular instances with one unbounded buyer.

What failed:
- Bending revenue curves away from triangles.
- Random-start triangular searches.
- More buyers past about 10.
- SLSQP on raw curve vertices, which broke down numerically.

We rounded the 11-buyer optimum to 15 decimals and swapped Tri(inf) for Tri(10^12, 10^-12) so that everything is a finite rational instance. We then certified it with arb (two methods) and independently in mpmath. Three fresh-context skeptics checked it before packaging.

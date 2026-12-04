from chain import *
from scipy.optimize import minimize_scalar
# 3 buyers: Tri(inf), Tri(v1,1/v1^2), point mass v2
r = minimize_scalar(lambda v1: -(chain([v1]) or (0,))[0], bounds=(1.01, 3), method='bounded', options={'xatol':1e-12})
o = chain([r.x]); print("n=3 opt v1 v2 q1:", o[0], o[1], o[2], "1/v1^2=", 1/r.x**2)
# JLTX 4-buyer printed v's -> chain-equalised value
o = chain([1.8512, 0.9700]); print("n=4 chain at JLTX v1,v2:", o)

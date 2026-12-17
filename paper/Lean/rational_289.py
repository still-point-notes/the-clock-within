"""Exact checks of the fixed numerical comparisons in the Lean plan.
The general argument still needs formalization. CC0 1.0."""
from fractions import Fraction as Q
from math import prod, factorial
def d(z): return (1-Q(7,2)*z+z*z)/(1-z/2)
L,U,c=Q(7,5),Q(149,100),Q(289,1000)
def K(u): return prod(d(u/4**j) for j in (2,3,4))*(1-Q(31,30)*u/4**4)
x=U*c
for name,val in [
 ('low',1-d(L)*d(L/4)),
 ('high',d(U)*d(U/4)*K(U)-1),
 ('width',K(U)*sum(x**i/factorial(i) for i in range(6))-1)]:
    assert val>0
    print(name,'margin',val,'~',float(val))

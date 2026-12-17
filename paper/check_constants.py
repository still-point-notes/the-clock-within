"""Rational upper bounds for the coefficient norm and the shuffled lag-one null."""
from fractions import Fraction as F
from math import factorial as fact

def expupper(x):
    assert 0<=x<42
    return sum(x**k/fact(k) for k in range(41))+x**41/fact(41)/(1-x/42)
def eminusupper(x):
    return 1/sum(x**k/fact(k) for k in range(41))
v=F(1)
for j in range(1,9):
    h=F(j+2,2*max(3,2**j))
    z=eminusupper(F(j+2,2))
    v*=(1+z)/(1/expupper(F(3,2)*h)-z)
assert v<80
zsum=eminusupper(F(11,2))/(1-eminusupper(F(1,2)))
assert zsum<F(11,1000)
h=F(12,512)
assert h<F(24,1000)
upper=80*expupper(F(3,2)*h+4*zsum)*2/(1-eminusupper(F(7,5)))
assert upper<240
print('First eight, full upper',float(v),float(upper))
null=F(21*fact(480),fact(96)**5*5**480)
print('480 row false positive upper',float(null))

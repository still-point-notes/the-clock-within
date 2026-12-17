"""The Clock Within. All comparisons in this file are exact. CC0 1.0."""
from fractions import Fraction as Q
from math import factorial

def d(z):
    return 1 - 2*z*(3-z)/(2-z)
def partial(x,n):
    prod=Q(1)
    for j in range(2,n):
        prod*=d(x/4**j)
    return prod
def bracket(x,n):
    # 0 <= 1 - d(x/4**j) <= 3.1*x/4**j for j>=2.
    v=partial(x,n)
    return (v*(1-Q(31,10)*x*Q(4,3*4**n)),v)
def expbound(z,n=24):
    assert 0<z<1
    s=sum(z**j/factorial(j) for j in range(n+1))
    return s,s+z**(n+1)/factorial(n+1)/(1-z/(n+2))
l,u=Q('1.4850074669192'),Q('1.4850074669193')
a,b=Q('0.2885145948241'),Q('0.2885145948243')
N=26
_,al=bracket(l,N)
au,_=bracket(u,N)
tests=(1-d(l)*d(l/4)*al,d(u)*d(u/4)*au-1,
       1-al*expbound(l*a)[1],au*expbound(u*b)[0]-1)
assert min(tests)>0
print('All four exact inequalities hold. Margins for display only')
print([float(t) for t in tests])
print('Rate between',float(l),float(u))
print('Supremum of widths between',float(a),float(b))
# A small table, purely illustrative. No eigensolver needed.
from math import log
for n in (2,3,4,5,6,7,12):
    x,y=Q(14,10),Q(15,10)
    for _ in range(48):
        t=(x+y)/2
        if d(t)*d(t/4)*partial(t,n)<1: x=t
        else:y=t
    a0=partial(t,n)
    b0=1/(1-t/(2*4**(n-1)))
    print(n,'%.10f %.10f %.10f %.10f'%(float(t),float(a0),float(b0),log(b0/a0)/float(t)))

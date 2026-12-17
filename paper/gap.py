"""Certifying a gap. Determinants and design checks, not a physical trial. CC0."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import brentq
from scipy.special import ndtri
for p in (1,2,4):
    x,y=F(1,p+2),F(10,27*(p+1))+F(20,27*(p+4))
    print(p,x,y,x-y)
    assert x-y==(F(1,324) if p==2 else 0)
def gap(T,p=1.,l=2.,q=4.,check=False):
    def K(x,y):return -np.expm1(-(x+y)*T)/(x+y)
    B=np.array([p,q])
    G=K(B,B[:,None])
    v=K(B,l)
    b=np.linalg.solve(G,v)
    r2=K(l,l)-v@b
    assert min(b)>0 and r2>0
    if check:
        for x in (np.geomspace(p*.001,p*.9999,200),np.geomspace(p*1.0001,q*.9999,200),np.geomspace(q*1.0001,q*1000,200)):
            z=K(x,l)-b@K(B[:,None],x)
            assert (z*(x-p)*(q-x)>0).all()
    return b,r2*2*l
for t in [.5,1,np.log(20)/2,1.9537321022067984,2.5,3,4,10,np.inf]:
    b,g=gap(t,check=True)
    print('T, mimic, fraction of ultimate gap energy, required R',t,b,81*g,2*ndtri(.95)/np.sqrt(g))
print('95 percent gap energy time',brentq(lambda x:gap(x)[1]*81-.95,1.,10.))
print('W endpoint, middle means and variance')
r=np.array([1.,2.,4.])
C=2*np.sqrt(r*r[:,None])/(r+r[:,None])
w=np.array([-10*np.sqrt(2)/3,9,-10*np.sqrt(2)/3])
print(w@C, w@C@w)
assert np.allclose(w@C,[0,1/9,0]) and np.isclose(w@C@w,1)

"""Short note, numerical checks of the two-stock version. CC0."""
import numpy as np
from scipy.linalg import expm

def ring(k):
    n=len(k)
    A=np.zeros((2*n,2*n))
    for j,rate in enumerate(k):
        s=2*j
        A[s:s+2,s:s+2]=rate*np.array([[-1.5,2],[1,-2]])
        A[(s+2)%(2*n),s]+=rate/2
    return A

def state(gaps):
    x=np.array([2/3,1/3])
    for n,t in enumerate(gaps,2):
        x=expm(ring(4.**(-np.arange(n)))*t)@np.r_[x,0.,0.]
    return x

x=state([4,16,64])
y=state([4.17,8,66.23])
print('Two-stock half-sum',np.linalg.norm(x-y,1)/2)
print('Total check',x.sum(),y.sum())
assert .00099513<sum(abs(x-y))/2<.00099514
# Numerical check of the gain cancellation on the same time grid
# for the slow and the constant modes. Finite precision. No fitted curves.
for n in range(2,8):
    k=4.**np.arange(n-1,-1,-1)
    A=ring(k)
    rates,V=np.linalg.eig(-A)
    ix=np.argsort(rates.real)
    assert abs(rates.imag).max()<1.e-8
    rates,V=rates.real[ix],V[:,ix].real
    rates[0]=0.
    W=np.linalg.inv(V)
    w=W[1,:]/W[1,0]
    v=-V[:,1]/V[-1,1]
    lam=rates[1]
    h=np.array([(j+2)/(2*max(3,2**j)) for j in range(1,2*n-1)])
    # return the coefficients for either target, combine duplicate lags
    def weights(target):
        t=np.array([0.,1.])
        b=rates[1-target]
        a=rates[target]
        f=np.array([-np.exp(-b),1])/(np.exp(-a)-np.exp(-b))
        for j,step in enumerate(h):
            t=np.r_[t,t+step]
            z=np.exp(-rates[j+2]*step)
            f=np.r_[-z*f,f]/(np.exp(-a*step)-z)
        t,ix=np.unique(t,return_inverse=True)
        return t,np.bincount(ix,weights=f)
    t,F0=weights(0);u,F1=weights(1)
    assert np.allclose(u,t) and t.max()<=2.75 and max(sum(abs(F0)),sum(abs(F1)))<240
    z=np.r_[np.arange(1.,2*n-1),0.,0.]
    z=z/z.sum()
    # Compute the measured last middle at arbitrary gain. Matrix
    # diagonalization is also used here, so this is a consistency check.
    gain=3.37
    record=gain*np.exp(-np.outer(t,rates))@(V[-1,:]*(W@z))
    B=-(w@v)*(F1@record)/(3*sum(1/k)*(F0@record))
    print('levels, points, gain-free B error',n,len(t),abs(B-w@z))
    assert abs(B-w@z)<1.e-9

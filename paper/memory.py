"""A local filter for the age of an opening and signed interventions. CC0 1.0."""
import numpy as np
from scipy.linalg import expm,eig
from math import exp,log
from functools import lru_cache

def ring(n):
    A=np.zeros((2*n,2*n))
    for j in range(0,2*n,2):
        r=4.**(n-1-j//2)
        A[j:j+2,j:j+2]=np.array([[-1.5,2],[1,-2]])*r
        A[(j+2)%(2*n),j]=r/2
    return A

@lru_cache(None)
def modes(n):
    A=ring(n)
    vals,vl,vr=eig(-A,left=True,right=True)
    ix=np.argsort(vals.real)
    assert np.max(abs(vals.imag))<1e-9
    lam=vals[ix[1]].real
    w=vl[:,ix[1]].real; w=w/w[0]
    v=vr[:,ix[1]].real; v=-v/v[-1]
    assert 1.4<lam<1.5 and w[:-2].min()>.61 and w[:-2].max()<1.24
    rates=vals[ix].real; rates[0]=0
    X=vr[:,ix].real
    return rates,X,np.linalg.inv(X),w,w@v

@lru_cache(None)
def filt(n,rho):
    rates,X,U,w,c=modes(n)
    a=rates[1]
    # Linear combination of future M readings, in absolute stock at the
    # beginning of the measurement. First eliminate the growth term.
    t=np.array([0.,1.])
    h=np.array([1.,-exp(-rho)])/(1-exp(-(a+rho)))
    for j,b in enumerate(rates[2:],1):
        d=(j+2)/(2*max(3,2**j))
        assert b>max(3,2**j)-1e-8
        z=exp(-b*d)
        t=np.r_[t,t+d];h=np.r_[-z*h,h]/(exp(-a*d)-z)
    t,inv=np.unique(t,return_inverse=True)
    h=np.bincount(inv,weights=h)
    return t,h

def simulate(N=600):
    rng=np.random.default_rng(82934)
    fails=[]; worst=0; longest=0;max_err=0;amps=[];badstate=[]
    for i in range(N):
        n=2+i%6
        r=(0.,.1,.5,1.,3.)[(i//6)%5]
        z=rng.dirichlet([1.,1.])
        for m in range(2,n+1):
            z=np.r_[z,0.,0.]
            wait=rng.uniform(.001,1.55)
            A=ring(m)
            if m==n:
                initial=z.copy()
            # global r in final outer units, each wait also in those units
            L=A*(4.**(n-m))-r*np.eye(2*m)
            L[0,:]+=r
            z=expm(L*wait)@z
            z/=z.sum()
        rates,X,U,w,c=modes(n)
        a=rates[1]; b=r/(a+r)
        lo=(1-b)*.61**(1+r/a)
        hi=1.24-b
        if not lo<=w@initial-b<=hi:badstate.append(i)
        # local trace from modal solution of the physical (unnormalized) system
        t,h=filt(n,r)
        if r:
            steady=np.linalg.solve(r*np.eye(2*n)-A,np.eye(2*n)[0]*r)
        else:
            steady=np.zeros(2*n)
        y=np.exp(-t[:,None]*rates)@(X[-1,:]*(U@(z-steady)))+steady[-1]*np.exp(r*t)
        B=-c*(h@y)
        max_err=max(max_err,abs(B-(w@z-b)))
        predicted=np.log(np.array([lo,hi])/B)/(a+r)
        longest=max(longest,np.ptp(predicted))
        worst=max(worst,np.sum(abs(h)))
        if not predicted[0]-1e-8<=wait<=predicted[1]+1e-8:fails.append(i)
    print("seed 82934, N",N,"bad starting projections",badstate,"age failures",fails)
    print("max projection error, longest interval, max filter l1",max_err,longest,worst)
    for n in [2,3,4,5,6,7]:
        rates,X,U,w,c=modes(n); t,h=filt(n,0.)
        print("levels, slow, fast, l1, conversion, distinct times",n,rates[1],rates[-1],sum(abs(h)),c,len(h))
    return fails

def probes():
    rng=np.random.default_rng(8519)
    n=89
    signs=2*rng.integers(0,2,(10000,n))-1
    # Leftovers can react to past signs. Current sign remains private.
    background=.001*np.column_stack([np.ones(10000),signs[:,:-1]])
    error=rng.normal(0,.001,(10000,n))-rng.normal(0,.001,(10000,n))
    for b in [0.,.1]:
        responses=background+error+.01*signs*(.35+b)
        estimates=(responses*signs).mean(axis=1)/.01
        print("seed 8519, bias, mean, misses beyond 0.05 of intrinsic",b,estimates.mean(),np.sum(abs(estimates-.35)>.05))
if __name__=='__main__':
    simulate()
    probes()

"""Which two modal readings best reject an equilibrated predecessor? CC0."""
from memory import *
from itertools import combinations
from scipy.optimize import brentq
def example():
    n=5
    d,X,U,w,c=modes(n)
    # Unit maximum absolute coordinate weight for every reported reading.
    W=U[1:]/np.max(np.abs(U[1:]),axis=1)[:,None]
    def equilibrium(m):
        v=4.**np.arange(m); v/=v.sum()
        return np.ravel(np.column_stack((2*v/3,v/3)))
    prev=expm(ring(n-1)*.25)@np.r_[equilibrium(n-2),0.,0.]
    B=W[:,:-2]@prev; Z=W[:,:-2]@equilibrium(n-1)
    d=d[1:]
    print("spectrum",d)
    # B and Z have the same sign in this particular example for most modes.
    # The test uses a common absolute tolerance in normalized modal amplitudes.
    def critical(i,j,t):
        a=np.array([i,j]); z=abs(Z[a]); b=B[a]*np.sign(Z[a])*np.exp(-t*d[a]); rates=d[a]
        def err(u):return b-z*np.exp(-rates*u)
        # maximum absolute residual is minimized where the increasing
        # residuals straddle zero symmetrically, or at an endpoint
        if sum(err(0))>=0: return max(abs(err(0)))
        if sum(b)<=0:return max(abs(b))
        u=brentq(lambda h:sum(err(h)),0,1000,xtol=1.e-15)
        return max(abs(err(u)))
    for t in [0,.05,.1,.2,.4,.8,1.,1.4,2.,3.]:
        scores=sorted(((critical(i,j,t),i,j) for i,j in combinations(range(len(d)),2)),reverse=True)
        a,i,j=scores[0]
        print("t",t,"best",d[i],d[j],"budget",a,"first two",critical(0,1,t),"first and third",critical(0,2,t))
if __name__=='__main__':example()

"""Two decay rates remove the latest age from the dating problem. CC0."""
from memory import *

def example(n=6,t=.4):
    s,X,U,w,c=modes(n)
    y,Y,V,_,_=modes(n-1)
    R=np.array([U[j]/U[j,0] for j in [1,2]])
    a=s[1:3]
    B=R[:,:-2]@Y
    z=B[:,0]*V[0,0]
    K=B[:,1]*V[1,0]
    # triangle inequality over all possible stocks before the last two insertions
    C=np.array([sum(abs(b[j])*np.max(abs(V[j,:-2])) for j in range(1,len(b))) for b in B])/abs(z)
    Dcoef=K/(z*a)
    print('rates, rest, K, K/(lambda*z), C',a,z,K,Dcoef,C)
    p=4.**np.arange(n-2,dtype=float)
    p=p/p.sum()
    p=np.r_[np.ravel(np.column_stack([2*p/3,p/3])),0.,0.]
    for d in (.25,.5,1.,2.,3.,4.,5.):
        start=expm(ring(n-1)*d)@p
        bands=R[:,:-2]@start * np.exp(-a*t)
        q=np.log(bands/z)/a
        signal=q[1]-q[0]
        cr=abs(signal)/sum(1/a)
        # independent absolute error on both amplitudes
        lo=0;hi=min(bands)
        for _ in range(55):
            mid=(lo+hi)/2
            v=(np.log((bands[1]-mid)/z[1])/a[1]-np.log((bands[0]+mid)/z[0])/a[0])
            if v>0:lo=mid
            else:hi=mid
        # two log errors <= 0.001
        lower=abs(signal)-.001*sum(1/a)
        upper=max(log(2*max(C)),log(2*sum(C/a)/lower))/y[1] if lower>0 else np.inf
        print('%g %.8g %.8g %.8g %.8g %.8g %.8g'%(d,*bands,signal,cr,lo,upper))
if __name__=='__main__':
    example()

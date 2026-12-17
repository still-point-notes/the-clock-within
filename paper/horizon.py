"""Single snapshot calculations. Units are newest-clock time, total stock 1."""
from blur import *
from scipy.optimize import brentq
n=5;rates,V,U,_,_=modes(n)
q=4.**np.arange(n-2);q/=q.sum()
before=expm(ring(n-1)*.25)@np.r_[np.ravel(np.column_stack([2*q/3,q/3])),0.,0.]
def read(p,t):
    return V[-2:]@(np.exp(-rates*t)*(U@np.r_[(1-p)*before,p,0]))
def phi(x):return (x+np.expm1(-x))/2
for r in [.001,.01,.05,.2,.49]:
    out=[]
    for p in [0,.2]:
        time=brentq(lambda t:read(p,t)[1]/read(p,t)[0]-r,1.e-8,14)
        s,m=read(p,time);out.append([time,s,m])
    s,m=out[1][1:]
    critical=brentq(lambda e:phi(max(s-2*e,0))-m-2*e,0,.25) if phi(s)>m else 0.
    print('ratio',r,'empty/stocked (age,S,M)',np.array(out).ravel(),'age ratio',out[0][0]/out[1][0],'S half-gap',abs(out[0][1]-s)/2,'safe error',critical)
for p in [0,.2]:
    for eps in [.01,.001,.0001,.00001]:
        def f(t):
            s,m=read(p,t)
            return abs(s-2*m)/3-eps
        grid=np.linspace(0,15,3001); vals=np.array([f(t) for t in grid])
        i=np.where(vals>0)[0][-1]
        h=brentq(f,grid[i],grid[i+1])
        # triangle bound on all further times, starting with h + .01
        coeff=np.array([1.,-2.])@V[-2:]*(U@np.r_[(1-p)*before,p,0])/3
        hs=brentq(lambda t:abs(coeff[1:])@np.exp(-rates[1:]*t)-eps,0,20)
        print('preload,eps,last crossing,no later than',p,eps,round(h,7),round(hs,7))

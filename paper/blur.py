"""Local records with bounded noise. Numerical enclosures, not interval arithmetic. CC0."""
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import expm
from memory import ring,modes
from functools import lru_cache

@lru_cache(None)
def model(n):
    rates,V,U,_,_=modes(n)
    sample=np.linspace(0,1.2,25)
    O=np.vstack([V[-2:]*np.exp(-t*rates) for t in sample])
    return rates,O,U

def bounds(y,e,n=5,empty=False,limit=5.,step=0.0008):
    # Columns are observable curves starting in the allowed individual stores.
    w,O,U=model(n); U=U[:,:-2 if empty else -1]
    def H(t):return (O*np.exp(-w*t))@U
    # Tail: every column from every state is within this distance of equilibrium.
    eq=O[:,0]*U[0,0]
    tail=max(abs(y-eq))<=e+np.max(abs((O*np.exp(-w*limit))@model(n)[2]-eq[:,None]))
    todo=[(0.,limit)]
    possible=[];best=np.inf; witness=None; count=0
    while todo:
        l,r=todo.pop()
        t=(l+r)*.5; h=(r-l)*.5
        P=H(t); m,k=P.shape
        A=np.vstack([P,-P])
        lp=linprog(np.r_[np.zeros(k),1],A_ub=np.c_[A,-np.ones(2*m)],b_ub=np.r_[y,-y],A_eq=np.array([np.r_[np.ones(k),0.]]),b_eq=[1.],method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        count+=1
        if not lp.success:raise RuntimeError(lp.message)
        a=lp.x[:-1]; a=np.maximum(0.,a); a/=sum(a)
        err=np.max(abs(P@a-y))
        if err<best:best=err;witness=(t,a)
        # Verify a separating weighted sum. The certificate holds for the
        # whole subinterval by Taylor enclosure, using modal absolute values.
        b=lp.ineqlin.marginals; v=b[m:]-b[:m]; v=v/max(1.,np.sum(abs(v)))
        z=v@O
        margin=(z*np.exp(-w*t))@U-v@y
        slope=abs((z*w*np.exp(-w*t))@U)
        bend=(abs(z)*w*w*np.exp(-w*l))@abs(U)
        # Also use universal 2-Lipschitz bound for the slow local readings.
        if min(margin-np.minimum(2*h,slope*h+.5*bend*h*h))>e+1.e-9:continue
        if r-l<=step or err+2*h<=e:
            possible.append((l,r));continue
        # A single feasible distribution may also certify the entire interval.
        f=U@a
        vel=abs(O@(w*np.exp(-w*t)*f))
        acc=abs(O)@(w*w*np.exp(-w*l)*abs(f))
        if max(abs(P@a-y)+vel*h+acc*h*h)<e:
            possible.append((l,r));continue
        todo.extend([(l,t),(t,r)])
    return (min((a for a,b in possible),default=None),np.inf if tail else max((b for a,b in possible),default=None),best,count)

def record(n,age,p):
    # first three settled, then a short fourth opening, then the fifth
    q=4.**np.arange(n-2); q/=q.sum()
    x=expm(ring(n-1)*.25)@np.r_[np.ravel(np.column_stack([2*q/3,q/3])),0.,0.]
    # A fixed fraction is transferred from each old store.
    x=np.r_[(1-p)*x,p,0.]
    return np.concatenate([(expm(ring(n)*(age+h))@x)[-2:] for h in np.linspace(0,1.2,25)])
if __name__=='__main__':
    rng=np.random.default_rng(44612)
    noise=rng.uniform(-1,1,50)
    for age in [.1,.4,1.]:
        for p in [0,.2]:
            y=record(5,age,p)
            for e in [.0001,.001,.01]:
                for empty in ([True,False] if p==0 else [False,True]):
                    if empty and p>0 and e!=.001:continue
                    B=bounds(y+e*noise,e,empty=empty,step=.003 if e>=.001 else .0008)
                    print(age,p,e,'empty' if empty else 'free',*B,flush=True)

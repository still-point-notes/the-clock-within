"""Reconstruct histories from ideal chart derivatives. Python 3, mpmath. CC0 1.0."""
import random, json
from mpmath import mp
mp.dps=110
zero=mp.mpf(0); one=mp.mpf(1)
def eyevec(n,i):
    b=mp.zeros(n,1);b[i]=1
    return b

def mat(k,g):
    n=2*len(k); A=mp.zeros(n)
    for i,r in enumerate(k):
        j=2*i
        A[j,j]=-(1+g)*r
        A[j,j+1]=2*r
        A[j+1,j]=r
        A[j+1,j+1]=-2*r
        A[j,(j-2)%n]+=g*k[i-1]
    return A

def dyn(k,g,a,r):
    A=mat(k,g); n=A.rows
    B=mp.zeros(n+1);B[:n,:n]=A
    for i in range(n): B[0,i]+=r
    B[0,n]=a
    return B

def add_empty(x,i):
    return mp.matrix(list(x[:2*i])+[zero,zero]+list(x[2*i:]))
def chart(x,A,coef,L=14):
    # Coefficients in a local coordinate u satisfying dt/du=coef[0]+coef[1]*u.
    out=[[],[]]; prev=mp.zeros(x.rows,1)
    for j in range(L+1):
        for i in range(2):out[i].append(x[i])
        prev,x=x,A*(coef[0]*x+coef[1]*prev)/(j+1)
    return out

def trial(rand,n,q,case):
    g=mp.mpf(rand.choice(['0.5','1','1.3']))
    a=mp.mpf('0.14') if case==1 else zero
    r=mp.mpf('0.19') if case==2 else zero
    k=[one]; pos=list(range(1,n));rand.shuffle(pos); seq=[]; elapsed=zero
    # fastest is the learner, and receives the feed
    x=mp.matrix(['0.8','0.2',1])
    for j in pos:
        rate=q**(-j); k.append(rate);k.sort(reverse=True)
        x=add_empty(x,k.index(rate))
        h=mp.mpf(rand.randint(6,40))/100
        A=dyn(k,g,a,r); x=mp.expm(A*h)*x
        seq.append((rate,h))
    def record(x):
        return chart(x,A,(mp.mpf(rand.randint(3,28))/10,mp.mpf(rand.randint(-9,9))/10))
    left=record(x)
    eps=x[1]/9; x[0]+=eps;x[1]-=eps
    return (left,record(x)),(k,g,a,r,seq[::-1])

def mul(x,y):
    return [sum(x[i]*y[j-i] for i in range(j+1)) for j in range(min(len(x),len(y)))]
def div(x,y):
    z=[]
    for j in range(min(len(x),len(y))):z.append((x[j]-sum(z[i]*y[j-i] for i in range(j)))/y[0])
    return z
def diff(x):return [(j+1)*x[j+1] for j in range(len(x)-1)]
def timed(z):
    S,M=z
    b=div([s-2*m for s,m in zip(S,M)],diff(M))
    result=[]
    for j in range(len(S)):
        result.append(S[0])
        S=mul(b,diff(S))
    return result

def map_from_jumps(x,y):
    u=[(v-w)/(y[0]-x[0]) for v,w in zip(y,x)]
    g=-u[1]-3
    L=len(u)
    D=[one,3+g,2*g]+[zero]*(L-3)
    Z=div([one]+[zero]*(L-1),mul(D,u))
    F=[one-Z[0]]+[-t for t in Z[1:]]
    n=next(j for j,t in enumerate(F) if abs(t)>mp.mpf('1e-62'))
    assert 2*n<=L
    logder=div(diff(F[n:]),F[n:])
    powers=[mp.mpf(2),g+3]
    poly=[one]
    for i in range(1,n):
        if i>=2:powers.append((g+3)*powers[-1]-2*g*powers[-2])
        p=(-1)**i*logder[i-1]/(powers[i]-2**i)
        if i==1:ps=[zero]
        ps.append(p)
        poly.append(-sum(ps[j]*poly[i-j] for j in range(1,i+1))/i)
    poly.append((-1)**n*F[n]/g**n)
    return sorted(mp.polyroots(poly,maxsteps=500,extraprec=150),reverse=True),g

def recover_state(k,g,Y):
    A=mat(k,g);d=A.rows; b=eyevec(d,0);c=b.T
    # characteristic via Newton sums of matrix traces
    coeff=[one]; tr=[zero]; P=mp.eye(d)
    for j in range(1,d+1):
        P=A*P;tr.append(sum(P[i,i] for i in range(d)))
        coeff.append(-sum(coeff[j-i]*tr[i] for i in range(1,j+1))/j)
    V=[sum(coeff[i]*Y[d-i+h] for i in range(d+1)) for h in [0,1]]
    r=a=zero
    if abs(V[0])>mp.mpf('1e-55'):
        r=V[1]/V[0]
        L=r*mp.eye(d)-A;L[:,0]=b
        force=V[0]/mp.det(L)
    else:force=zero
    original_force=force
    O=mp.zeros(d); f=mp.zeros(d,1); v=mp.zeros(d,1)
    for j in range(d):
        O[j,:]=c; v[j]=Y[j]-f[0]
        c=c*A;f=A*f+b*force; force*=r
    x=mp.lu_solve(O,v)
    # Recover the intercept continuously, including near r=0.
    a=original_force-r*sum(x)
    return mp.matrix(list(x)+[one]),a,r

def peel(X,k,g,a,r):
    # Boundary is reached simply in an S stock and quadratically in its M.
    k=k[:]; seq=[]
    while len(k)>1:
        A=dyn(k,g,a,r);d=A.rows-1
        # Local Taylor evaluator for this bounded set of short waits
        coeff=[X]
        for j in range(1,92):coeff.append(-A*coeff[-1]/j)
        def val(i,t):return mp.polyval([p[i] for p in coeff[::-1]],t)
        lo=zero; hi=one
        if min(val(i,hi) for i in range(0,d,2))>=0:
            # include M in the bracket for completeness
            assert min(val(i,hi) for i in range(d))<0
        for _ in range(13):
            t=(lo+hi)/2
            if min(val(i,t) for i in range(d))<0: hi=t
            else:lo=t
        j=min(range(0,d,2),key=lambda i:val(i,hi))
        t=mp.findroot(lambda t:val(j,t),(lo,hi),tol=mp.mpf('1e-77'))
        z=mp.matrix([val(i,t) for i in range(d+1)])
        assert abs(z[j+1])<mp.mpf('1e-34')
        seq.append((k.pop(j//2),t))
        X=mp.matrix(list(z[:j])+list(z[j+2:]))
    return seq

def solve(records):
    X,Y=[timed(z) for z in records]
    k,g=map_from_jumps(X,Y)
    state,a,r=recover_state(k,g,X)
    return k,g,a,r,peel(state,k,g,a,r)

if __name__=='__main__':
    rand=random.Random(47351); fails=[];err=zero
    for i in range(60):
        n=2+i%5;q=mp.mpf('2.5' if (i//5)%2 else '4.0')
        rec,truth=trial(rand,n,q,i%3)
        try:
            p=solve(rec)
            assert len(p[0])==n and len(p[-1])==n-1
            flat=lambda x: x[0]+list(x[1:4])+[t for row in x[-1] for t in row]
            e=max(abs(u-v) for u,v in zip(flat(p),flat(truth)))
            err=max(e,err)
            if e>mp.mpf('1e-12'):fails.append([i,str(e)])
        except Exception as e:fails.append([i,repr(e)])
        if (i+1)%10==0: print(i+1,mp.nstr(err,6),len(fails),flush=True)
    print(json.dumps(dict(seed=47351,failures=fails,worst_returned_error=mp.nstr(err,9))))

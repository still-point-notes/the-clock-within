"""CC0 1.0. Numerical illustration only. Waits measured in the last level's clock."""
import mpmath as mp
mp.mp.dps=65
def gen(ks):
    a=mp.zeros(2*len(ks))
    for i,k in enumerate(ks):
        j=2*i
        a[j,j]=-3*k/2
        a[j,j+1]=2*k
        a[j+1,j]=k
        a[j+1,j+1]=-2*k
        a[(j+2)%a.rows,j]+=k/2
    return a
mats=[gen([64,16,4,1][:n]) for n in range(2,5)]
def run(u,v,t):
    x=mp.matrix([mp.mpf(2)/3,mp.mpf(1)/3])
    for A,h in zip(mats,[u,v,t]):
        x=mp.expm(A*h)*mp.matrix(list(x)+[0,0])
    return x
def show(tag,values):
    print(tag,*(mp.nstr(q,36) for q in values))
waits=list(map(mp.mpf,['0.03','0.05','0.300']))
x=run(*waits)
y=run(*map(mp.mpf,['0.18492','0.02823','0.305']))
show('first S M',[x[6],x[7]])
show('pasted rounded S M',[y[6],y[7]])
def err(u,v):
    d=run(u,v,mp.mpf('.305'))-x
    return d[6],d[7]
u,v=mp.findroot(err,(mp.mpf('.18492'),mp.mpf('.02823')),tol=mp.mpf('1e-55'))
y=run(u,v,mp.mpf('.305'))
show('new waits',[u,v,mp.mpf('.305')])
show('refined S M',[y[6],y[7]])
show('maximum discrepancy',[max(abs(y[i]-x[i]) for i in (6,7))])
show('initial slopes of S',[ (mats[-1]*w)[6] for w in (x,y)])
show('S M differences after 0.01 tick, second minus first',list(mp.expm(mats[-1]*mp.mpf('.01'))*(y-x))[6:])
assert u>0 and v>0 and max(abs(y[i]-x[i]) for i in (6,7))<mp.mpf('1e-50')

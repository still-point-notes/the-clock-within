"""Rational certificate for the crossing of two local records. CC0 1.0."""
from fractions import Fraction as F
def generator(n):
    A=[[0]*(2*n) for _ in range(2*n)]
    for j in range(0,2*n,2):
        k=4**(n-1-j//2)
        A[j][j]=-3*k; A[j][j+1]=4*k
        A[j+1][j]=2*k; A[j+1][j+1]=-4*k
        A[(j+2)%(2*n)][j]=k
    return A # twice the actual generator
def multiply(A,v):
    return [sum(a*x for a,x in zip(row,v) if a) for row in A]
def step(x,t):
    n=len(x)//2; L=2*4**(n-1);B=generator(n)
    for j in range(2*n):B[j][j]+=2*L
    assert min(map(min,B))>=0 and set(map(sum,zip(*B)))=={2*L}
    u,v=t.numerator,t.denominator
    p=den=1; y=z=x[:]; J=900
    for j in range(1,J+1):
        z=[u*i for i in multiply(B,z)]
        y=[a*2*v*j+b for a,b in zip(y,z)]
        p*=2*L*u
        den=den*2*v*j+p
    m=t*L
    err=2*F(p,den)*m/(J+1)/(1-m/(J+2))
    assert m<J+2 and err<F(1,10**28)
    return y
def observed(x,t):
    y=step(x,t);d=sum(y)
    A=generator(5)
    return [F(j,d) for j in y[-2:]],[F(j,2*d) for j in multiply(A,y)[-2:]]
def norm(A):return max(sum(map(abs,row)) for row in A)
def verify():
    x=step([2,1,8,4,32,16,0,0],F(1,4))
    a=x+[0,0];b=[4*i for i in x]+[sum(x),0]
    p=F('0.52874249468334');q=F('0.33320556822996')
    f,df=observed(a,p);g,dg=observed(b,q)
    R=[[F('19.17'),F('-36.84')],[F('19.17'),F('-42.39')]]; h=F(1,10**10)
    J=[[df[i],-dg[i]] for i in range(2)]
    dev=[[int(i==j)-sum(R[i][k]*J[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    resid=max(map(abs,multiply(R,[x-y for x,y in zip(f,g)])))+F(1,10**23)
    contraction=norm(dev)+norm(R)*2*1024**2*h+F(1,10**20)
    print('residual bound',float(resid),'derivative bound',float(contraction))
    assert resid<h/10 and contraction<F(1,10)
    print('common reading',list(map(float,f)),'S slopes',float(df[0]),float(dg[0]))
    for s in [F(1,20),F(1,10),F(1,4),F(1,2)]:
        u=observed(a,p+s)[0]; v=observed(b,q+s)[0]
        gap=max(abs(i-j) for i,j in zip(u,v))
        print('wait',s,'gap lower bound',float(gap-4*h-F(1,10**24)))
if __name__=='__main__':verify()

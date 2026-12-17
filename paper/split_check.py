"""Extra integer check for the 70/30 split. See twin.py for the crossing."""
from twin import *
# The four old levels are aggregated. Keep P,M,Q separately in level five.
A=[[0]*11 for _ in range(11)]
B=generator(4)
for i in range(8):
    for j in range(8):A[i][j]=20*B[i][j]
A[0][6]=0; A[8][6]=14;A[10][6]=6
A[0][8]=A[0][10]=5
A[8][8]=A[10][10]=-15
A[8][9]=A[10][9]=A[9][8]=A[9][10]=10
A[9][9]=-20
assert set(map(sum,zip(*A)))=={0}
def D(x,t):
    L=512;B=[row[:] for row in A]
    for j in range(11):B[j][j]+=10*L
    assert min(map(min,B))>=0
    u,v=t.numerator,t.denominator
    p=den=1;y=z=x[:];J=900
    for j in range(1,J+1):
        z=[u*i for i in multiply(B,z)]
        y=[a*10*v*j+b for a,b in zip(y,z)]
        p*=10*L*u
        den=den*10*v*j+p
    m=t*L
    assert 2*F(p,den)*m/(J+1)/(1-m/(J+2))<F(1,10**28)
    return F(y[8]-y[10],sum(y))
x=step([2,1,8,4,32,16,0,0],F(1,4))
empty=D(x+[0,0,0],F('0.52874249468334'))
def gap(j):
    return D([4*10000*v for v in x]+[j*sum(x),0,(10000-j)*sum(x)],F('0.33320556822996'))-empty
p=gap(7000); assert F('.0007239')<p<F('.0007241')
assert gap(6970)<-F('1e-7') and gap(6971)>F('1e-7')
print('Empty D / 70% D / gap',float(empty),float(empty+p),float(p))
print('Required fraction bracketed at 0.6970 and 0.6971. D slope magnitude at most 2.3.')

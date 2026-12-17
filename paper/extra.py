from memory import *
def three(n):
    A=np.zeros((3*n,3*n))
    for i in range(n):
        k=4.**(-i);j=3*i
        A[j:j+3,j:j+3]=k*np.array([[-1.5,1,0],[1,-2,1],[0,1,-1.5]])
        A[(j+3)%(3*n),[j,j+2]]+=.35*k
        A[(j+5)%(3*n),[j,j+2]]+=.15*k
    return A
def forward(x,hs):
    for i,h in enumerate(hs,2):
        x=expm(three(i)*h)@np.r_[x,0.,0.,0.]
    return x
if __name__=='__main__':
    A=three(4)
    for x in [[1,0,0],[.7,0,.3],[1/3]*3,[17/45,1/3,13/45],[0,1,0]]:
        diff=forward(x,[4,16,64])-forward(x,[4.17,8,66.23])
        print(x,np.linalg.norm(diff),max(abs(diff)),sum(abs(diff))/2)
    # Newest D, using the aggregate histories on p.19
    q=4.**np.arange(3); q/=q.sum()
    pre=expm(ring(4)*.25)@np.r_[np.ravel(np.column_stack([2*q/3,q/3])),0.,0.]
    C=np.zeros((11,11));C[:10,:10]=ring(5);C[-1,-1]=-1.5;C[-1,6]=.8
    def val(p,a,diff=0):
        return expm(C*a)@np.r_[(1-p)*pre,p,0.,diff]
    ta,tb=.52874249468334,.33320556822996
    x=val(0,ta); y=val(.2,tb,.08);z=val(.2,tb)
    d0=(x[-1]-z[-1])*exp(1.5*tb)
    print('S M D empty, 70percent, 50percent',x[-3:],y[-3:],z[-3:])
    print('gap in D, required D0,required P fraction',x[-1]-y[-1],d0,(1+d0/.2)/2)

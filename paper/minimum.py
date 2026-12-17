"""CC0 1.0. Symbolic and numerical checks for the minimum. Run with Python 3 + SymPy."""
import sympy as s
z,r=s.symbols('z r')
def gen(*ks):
    a=s.zeros(2*len(ks))
    for i,k in enumerate(ks):
        j=2*i
        a[j:j+2,j:j+2]=s.Matrix([[-3,4],[2,-4]])*s.Rational(k,2)
        a[(j+2)%a.rows,j]+=s.Rational(k,2)
    return a
def tr(A,out,x):
    return s.factor(((z*s.eye(A.rows)-A).inv()*s.Matrix(x))[out])
def char(A):
    return s.cancel(A.charpoly(z).as_expr()/z)
if __name__=='__main__':
    A=gen(4,1)
    B=gen(16,4)
    C=gen(16,4,1)
    d,D,E=map(char,(A,B,C))
    a=tr(A,3,[1,-1,0,0])
    mt=z*tr(A,3,[r,1-r,0,0])
    jp=2*z*tr(B,2,[s.Rational(2,3),s.Rational(1,3),0,0])
    h=tr(C,5,[-1,0,0,0,1,0])
    print('d,D,E',d,D,E)
    print('a, M_t, Jprime, h',a,mt,jp,h)
    print('m_t/a',s.cancel(mt/a))
    for poly in (d,D,E):
        print('rates',[-x for x in s.nroots(poly)])
    eq=lambda f: s.cancel(f)==0
    assert eq(d-(z**3+s.Rational(35,2)*z**2+65*z+60))
    assert eq(D-(z**3+70*z**2+1040*z+3840))
    assert eq(E-(z**5+s.Rational(147,2)*z**4+1302*z**3+8238*z**2+20496*z+16128))
    assert eq(a-2/d) and eq(mt-(8+r*z)*a)
    assert eq(jp-s.Rational(32,3)*(z+8)*(z+48)/D) and eq(h-D/E)
    def brackets(p,bs):
        assert s.degree(p,z)==len(bs)
        assert all(l<u and p.subs(z,-l)*p.subs(z,-u)<0 for l,u in bs)
        assert all(j<=k for (i,j),(k,l) in zip(bs,bs[1:]))
    brackets(d,[(1,2),(3,4),(12,13)])
    brackets(D,[(5,6),(13,14),(51,52)])
    brackets(E,[(s.Rational(7,5),s.Rational(3,2)),(3,4),(4,5),(12,13),(50,51)])
    print('All polynomial identities and bracket signs pass exactly.')

"""Best two-candidate Gaussian test. Equal priors. See p.23. CC0."""
from extra import *
from scipy.stats import norm
from scipy.linalg import null_space,solve_discrete_lyapunov
from scipy.optimize import brentq
x=[17/45,1/3,13/45]
v=forward(x,[4,16,64])-forward(x,[4.17,8,66.23])
Q=null_space(np.ones((1,12)))
A=Q.T@three(4)@Q
u=Q.T@v
def energy(h):
    E=expm(A*h)
    return u@solve_discrete_lyapunov(E.T,np.eye(11),method='bilinear')@u
def error(a):return norm.cdf(-np.sqrt(a)/.002)
print('now',error(u@u),'same start repetitions 95%',int(np.ceil((.002*norm.ppf(.95))**2/(u@u))))
for h in [.1,1.,4.,8.,16.,32.,64.]:
    print('spacing',h,'infinite sum',energy(h),'error',error(energy(h)))
print('critical 95% spacing',brentq(lambda h:error(energy(h))-.05,.01,64))
for n in range(1,2000):
    if error(energy(1)-(expm(A*n)@u)@solve_discrete_lyapunov(expm(A).T,np.eye(11),method='bilinear')@(expm(A*n)@u))<=.05:
        print('first n (spacing 1)',n)
        break

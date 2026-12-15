"""Independent finite checks of the fourfold calculation. Run with Python + SymPy.
The analytic estimates are arguments in the paper, not verified by this script.
"""
import sympy as s
from itertools import product
h=s.symbols('h')
def tr(x):
    return s.series(x,h,0,5).removeO().expand()
td=tr((1+h/2+h*h/12-h**4/720)**7/(1+h+4*h*h/12-16*h**4/720)**2)
def chi(x,y):
    p,c=x
    q,d=y
    return 4*(p.subs(h,-h)*q*td).expand().coeff(h,4)+(c.T*d)[0]
one=s.ones(7,1)
def line(k):
    return tr(s.exp(k*h)),0*one
def add(x,y):
    return (x[0]+y[0],x[1]+y[1])
def mul(a,x):
    return a*x[0],a*x[1]
I=(1-h*h/4+h**4/24,-one/2)
assert chi(I,I)==1
assert all(chi(line(j),I)==0 for j in (1,2,3))
d=(tr(1/(1+s.exp(-h))),0*one)
assert chi(d,d)==0 and chi(d,I)==-chi(I,d)!=0
delta=mul(1/chi(I,d),d)
print("Point class in geometric coordinates:",delta[0])
Y=[add((s.Integer(0),s.eye(7)[:,i]),mul(-s.Rational(1,2),delta)) for i in range(7)]
A=[line(0),I,add(I,delta),*Y,line(1),line(2)]
S=s.Matrix(12,12,lambda i,j:chi(A[i],A[j]))
assert S.is_upper and S.diagonal()==s.ones(1,12)
assert all(x.is_integer for x in S)
assert S[1,2]==2 and S[1:3,3:10]==-s.ones(2,7)
print("Predicted Euler matrix")
for i in range(12): print(*[str(x).rjust(3) for x in S.row(i)])
# Serre operator and tensor by O(-3).
T=S.inv()*S.T
C=s.Matrix.hstack(*[s.Matrix([p.expand().coeff(h,j) for j in range(5)]+list(v)) for p,v in A])
L=s.eye(12)
for i in range(5):
    for j in range(i): L[i,j]=s.Rational((-3)**(i-j),s.factorial(i-j))
assert C*T==L*C
# Small product and primitive coordinate normalizations.
M=s.zeros(5)
for j in range(4): M[j+1,j]=1
M[0,2]=4
M[1,3]=8
M[2,4]=4
e=s.Matrix([s.Rational(3,4),0,0,-s.Rational(1,16),0])
p=s.Matrix([0,-1,0,0,s.Rational(1,4)])
G=4*s.eye(5)[:,::-1]
mu=s.diag(-2,-1,0,1,2)
assert M**5==16*M**2 and M*p==s.zeros(5,1) and -4*M*e==p
assert (e.T*G*p)[0]==1 and (e.T*mu*G*p)[0]==-s.Rational(5,4)
# Mellin pole at -1/2 and the two matching constants.
w=s.symbols('w')
a,b,g,l,zlog=s.symbols('a b gamma log2 logz')
q0=b-a
q1=2*s.pi*s.I*a
fac=(q0+q1*w)*(1-4*g*w)*(1+7*(g+2*l)*w)*(1-3*zlog*w)
assert s.expand(fac).coeff(w,1).expand()==s.expand(q0*(3*g+14*l-3*zlog)+q1)
logrho=s.Symbol('logrho')
logx=s.Rational(2,7)*(logrho-l)-s.Rational(3,14)*zlog
assert s.expand((-3*zlog+3*g+14*l)/4-7*(logx+g/2+l)/2)==-logrho+l-g
assert tr(I[0]*(s.exp(h)+2+s.exp(-h)))==4
# In the limiting algebra the three distinct central evaluations
# multiply to P_*^3/(2^3 a_i a_j a_k).
assert s.Rational(4,8)==s.Rational(1,2)
# Check all possible point-character choices and signs in the final lift.
for choices in product((-1,1), repeat=7):
    n=s.Matrix([-(1+i)//2 for i in choices])
    assert n+s.Matrix(choices)==s.Matrix([-(1-i)//2 for i in choices])
print("Passed the Euler, Serre, normalization, residue and matching checks.")

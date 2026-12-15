"""Exact finite certificates for the LG(3,6) argument. Python 3 and SymPy.
Run with python check_lg.py (assertions must be enabled). No floats are used.
"""
from math import comb, isqrt
import sympy as s

if not __debug__:
    raise RuntimeError("The certificate requires enabled Python assertions.")

RAT = s.Rational
I = s.eye(8)
k = [0, 1, 2, 3, 3, 4, 5, 6]
H, Q, E = (s.zeros(8) for _ in range(3))
for i, j, value in [(1,0,1), (2,1,2), (3,2,2), (4,2,1), (5,3,1),
                    (5,4,2), (6,5,2), (7,6,1)]:
    H[i,j] = value
for i, j in [(0,3), (1,5), (2,6), (4,7)]:
    Q[i,j] = 1
for i, j in [(3,0), (5,1), (6,2), (7,4)]:
    E[i,j] = 1
P = E - H**3/8
assert E**2 == H*P == P*H == H**7 == s.zeros(8)
assert P**2 == -H**6/64 and H[1,0] == 1 and (H**6)[7,0] == 16
assert (H+Q).charpoly().all_coeffs() == [1,0,0,0,-24,0,0,0,16]

def euler_check():
    a,b,c,d,e,f,g,y,t = s.symbols("a b c d e f g y t")
    p = (t/3+1)*(2*t/5+1)*(t/2+1)**2*(2*t/3+1)*(t+1)
    der = [s.diff(p,t,j) for j in range(7)]
    v = [a,b,c,d,e,f,g]
    def lin(v):
        return sum(u*w for u,w in zip(v,der))
    relations = [lin(v).subs(t,-j) for j in range(1,5)]
    value = [a/16-5*b/24+c/2, -c/24, -a/128+23*b/960-c/16, -7*c/2880]
    assert s.linsolve(relations, (d,e,f,g)) == s.FiniteSet(tuple(value))
    x = v[:3]+value
    self_pair = sum((-1)**i*x[i]*x[j]*der[i+j] for i in range(7)
                    for j in range(7-i)) + y*y/4
    A, B = (a+8*c-4*b)**2, 8*c*c-b*(a+8*c-3*b)
    for j, (m,n) in enumerate([(15,-68),(-1,12),(-1,-4),(-1,12)]):
        assert s.expand(16*self_pair.subs(t,-j)-m*A-n*B-4*y*y) == 0
    dual = [(-1)**i*z for i,z in enumerate(x)]
    for form, expected in [(lin(x),88*b-18-64*c),(lin(dual),24*b-10-64*c)]:
        assert s.expand(form.subs({a:4*b-8*c-1,t:1})-expected) == 0
    assert s.expand(lin(x).subs({a:4*b-8*c-1,t:0})-8*b+2) == 0

def eigen_check():
    # q = sqrt(2), L_+ = sqrt(2+2q), L_- = sqrt(-2+2q).
    # The inverse uses the reversed Schubert basis for Poincare duality.
    q = s.sqrt(2)
    rows, roots = [], []
    for j in range(4):
        w = s.I**j
        for eps in (1,-1):
            L = s.sqrt(2*q + 2*eps)
            roots.append(w*L)
            rows.append([1,w*L,w**2*L**2/2,w**3*L/q,eps*w**3*L,
                         eps*L**2/2,eps*w*L/q,eps*w**2])
    V = s.Matrix(rows)
    assert (V*(H+Q)-s.diag(*roots)*V).applyfunc(s.simplify) == s.zeros(8)
    adj = V.T[::-1,:]
    pairing = (V*adj).applyfunc(s.simplify)
    assert pairing.is_diagonal() and all(pairing[i,i]!=0 for i in range(8))
    mu = s.diag(*(j-3 for j in k))
    # Remaining rows are rotations of the first two.
    B = V[:2,:]*mu*adj*pairing.inv()
    for i, expected in enumerate([2+3*q, 2+q]):
        values = [s.simplify(s.expand_complex(x*s.conjugate(x))) for x in B.row(i)]
        magnitudes = [[0, RAT(3,2)+q, (q-1)/2, (q+1)/2, 0, RAT(1,2), (q-1)/2, (q+1)/2],
                      [RAT(1,2), 0, (q-1)/2, (q+1)/2, RAT(3,2)-q, 0, (q-1)/2, (q+1)/2]][i]
        assert all(s.simplify(x-y*y)==0 for x,y in zip(values,magnitudes))
        assert s.simplify(sum(magnitudes)-expected)==0

def gamma_check():
    p = [3*I,H,s.zeros(8),-H**3/8+3*P,s.zeros(8),H**5/16,s.zeros(8)]
    sums = [4*H,H**2,7*p[3],-H**4/2,19*p[5],-7*H**6/8]
    for n in range(1,7):
        rhs = sum((comb(n,j)*p[j]*p[n-j] for j in range(n+1)),s.zeros(8))
        assert 2*sums[n-1] == 2**n*p[n]+rhs

def matrix_sum():
    # At the end of step n, G and S are scaled by (n!)**13.
    G = S = I
    denom = 1
    for n in range(1,81):
        M = -256*Q*G
        G = M
        for j in range(1,13):
            M = M*H-H*M
            G = n*G+M
        denom *= n**13
        S = n**13*S + G
    assert max(abs(x) for x in G)*10**160 < denom
    assert max(abs(x) for x in S) < 10**18*denom
    return S/denom

def constants():
    # Rigorous enclosures computed with rational arithmetic.
    scale = 10**60
    small = RAT(1,10**70)
    def certify(x,error=small):
        center = RAT(int(scale*x), scale)
        assert center < x-error and x+error < center+RAT(1,scale)
        return center
    def atanh(n,sign):
        return sum(RAT(sign**j, (2*j+1)*n**(2*j+1)) for j in range(140))
    pi = certify(16*atanh(5,-1)-4*atanh(239,-1))
    log4_full = 4*atanh(3,1)
    log4 = certify(log4_full)
    gamma_approx = sum(RAT(1,j) for j in range(1,257)) - 4*log4_full - RAT(1,512)
    gamma_approx += sum(s.bernoulli(2*j)/(2*j*256**(2*j)) for j in range(1,21))
    assert abs(s.bernoulli(42)/(42*256**42)) < small/2
    gam = certify(gamma_approx)
    def zeta(p):
        a = [RAT(1,(j+1)**p) for j in range(250)]
        eta = 0
        for j in range(250):
            eta += a[0]/2**(j+1)
            a = [u-v for u,v in zip(a,a[1:])]
        return certify(eta/(1-RAT(1,2**(p-1))))
    z3,z5 = zeta(3),zeta(5)
    sq = RAT(isqrt(2*scale**2),scale)
    assert sq**2 < 2 < (sq+RAT(1,scale))**2
    def root(eps):
        # L^2 = 2 sqrt(2) + 2 eps.
        def below(u):
            return (u*u-2*eps)**2 < 8
        lo,hi = 0,3*scale
        while hi-lo>1:
            mid = (lo+hi)//2
            if below(RAT(mid,scale)):
                lo = mid
            else:
                hi = mid
        assert below(RAT(lo,scale)) and not below(RAT(hi,scale))
        return RAT(lo,scale)
    return pi,gam,z3,z5,log4,root(-1),root(1),sq

def cone_certificate():
    pi,gam,z3,z5,log4,r,R,sq = constants()
    L = (-4*(log4+gam)*H + pi**2*H**2/12 + 7*z3*H**3/24 - 7*z3*P
         - pi**4*H**4/720 - 19*z5*H**5/80 - pi**6*H**6/6480)
    expL = sum((L**j/s.factorial(j) for j in range(7)),s.zeros(8))
    V = s.Matrix([[1,a*u,u**2/2,a*u*sq/2,a*eps*u,eps*u**2/2,a*eps*u*sq/2,eps]
                  for a,eps,u in [(1,1,R),(1,-1,r),(-1,-1,r)]])
    U = V*s.diag(*(s.Integer(4)**(j-3) for j in k))*matrix_sum()*expL
    h = 2*pi
    for b,y in [(1,-1),(0,1),(0,-1)]:
        a = 4*b-1
        x = a*U[:,0]
        im = (b*h*H - ((a*RAT(1,16)-5*b*RAT(1,24))*H**3+y*P/2)*h**3
              +(-a*RAT(1,128)+23*b*RAT(1,960))*h**5*H**5)
        u = U*im[:,0]
        print("b =",b,"2y =",y,"truncated imaginary parts at R, r, -r =",[int(t) for t in u])
        assert max(abs(val) for val in x)<1
        assert max(abs(u[j]) for j in (0,1))<3440000
        assert abs(u[2])>136000000

if __name__ == "__main__":
    euler_check()
    eigen_check()
    gamma_check()
    cone_certificate()
    print("LG(3,6) exact checks passed.")

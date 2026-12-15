"""Run python check_even.py. Standard library only.

Exact checks on formulas in the two drafts. No GW localization or analytic
Stokes data are computed by this program.
"""
from math import comb
from fractions import Fraction as Q

def binom(a, j):
    return comb(a, j) if a >= 0 else (-1)**j * comb(j-a-1, j)

def power(a, N):
    """(1-T)^a"""
    return [Q((-1)**j*binom(a, j)) for j in range(N+1)]

def mul(f, g):
    assert len(f) == len(g)
    return [sum(f[j]*g[i-j] for j in range(i+1)) for i in range(len(f))]

def add(f, g):
    return [a+b for a,b in zip(f,g)]

def scale(c, f):
    return [c*a for a in f]

def coeff(f,g,N):
    return sum(f[j]*g[N-j] for j in range(N+1))

def test(n):
    r, m, k, N = 2*n-1, 2*n+3, (n+1)//2, 2*n
    s, d = m-2, n-1
    sigma, ell = (-1)**(n//2), -Q(n%2,2)
    b = k-1-ell
    # Parity and marked tensor after rescaling v_i by i in odd n.
    assert (2*n+(n%2)*m)%4 == (0 if n%2 == 0 else 3)
    assert (n*(4-1)+n%2)%4 == (0 if sigma == 1 else 2)
    assert (-2*(n-1))%r==1
    assert 2*n+1-2*k-Q(r,2)>0
    assert (k-1)*(1+b)-k*b == ell
    # Positive and negative rotated arguments in units 2*pi/r.
    assert all(abs(j)*4<r for j in range(1-k,k))
    assert all(abs(2*j-r)*2<r for j in range(k,r-k+1))
    assert list(range(k,r-k+1))+[r+j for j in range(1-k,k)]==list(range(k,k+r))
    # Mellin constants and inner matching. Coordinates log z, gamma,
    # log 2, log rho, log a. Divide by kappa and omit the q1 term.
    M=[-Q(r,4),Q(r,4),Q(m,2),0,0]
    F=[-Q(r,2*m),Q(1,2),1,Q(2,m),-Q(2,m)]
    assert add(M,scale(-Q(m,2),F))==[0,-1,0,-1,1]
    assert Q(1,2)-Q(2*n+1,4)==-Q(r,4)
    assert Q(m,2)**2*(Q(1,2) if n%2 else 1)>1
    # Work in Q[T]/T^(N+1). x=1-T. Direct expansion of F(-H), F(H).
    X=lambda a:power(a,N)
    den=[Q(j+1,2**(j+2)) for j in range(N+1)]
    def poly(a):
        return add(scale(1+b,X(a)),scale(b,X(a+1)))
    u=2**n*(-1)**(k-1)
    fm=scale(u,mul(den,poly(k)))
    fp=scale(u,mul(den,add(scale(1+b,X(2-k)),scale(b,X(1-k)))))
    td=add(add(X(1),X(-1)),scale(2,X(0)))
    ambient=mul(fm,td)
    assert coeff(ambient,fp,N) == -Q(r,4)
    assert coeff(ambient,fp,N)+Q(m,4)==1
    for j in range(k,k+r):
        assert coeff(ambient,X(r-j),N)==0
    for j in range(-n,n+1):
        assert coeff(ambient,X(-j),N).denominator==1
        euler=coeff(fm,X(-1-j),n)+Q(m*sigma,4)
        assert euler.denominator==1
        assert 4*euler==m*sigma+(-1)**(k-1)*sum(
            2**p*(n+1-p+2*b)*X(k-j-1)[p] for p in range(n+1))
    if n==2:
        assert mul(fm,td)==scale(4,X(0))
    # Eta and alpha use the same two labels. Repeated alpha has
    # permanent two. Quadric contribution and localization signs.
    def excess(p,l,deg):
        return 2*n-3-(n-1)*p+(2*n-1)*(deg-l)+l
    assert [(p,l,deg) for p in range(3) for deg in range(1,n+1)
            for l in range(1,deg+1) if excess(p,l,deg)<=0]==[(2,1,1)]
    assert 2*n-5+(2*n-3)*d+s==(n-1)*s
    assert s-2-2*d==1
    assert 2*(-1)**(n-1)*(-1)**n*(s-2-2*d)==-2
    assert sum(comb(2*n, j)*(-2)**(2*n-3-j)*(2*n-2-j)
               for j in range(2*n-2))==0
    for c in (0,1):
        for components in (1,2,3):
            for degree in range(6):
                a=degree+c
                diff=components*(2*n-3)+(2*n-2)*degree+a-(2*n-2)*a
                assert diff==(components-c)*(2*n-3)+degree
                assert diff>0 or (components,c,degree)==(1,1,0)
    return fm[0], Q((-1)**n,2)

if __name__=="__main__":
    for n in range(2,25):
        rank,C=test(n)
        print(f"dim {2*n:2d}   first central rank {rank!s:>11}   predicted C_n {C!s:>4}   OK")
    print("Exact finite checks passed for 2 <= n <= 24.")


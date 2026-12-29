"""Uniform separation on [0,1] via a reciprocal resultant in the scale parameter."""
from math import comb, factorial
from flint import fmpz_poly, fmpq_poly, fmpq


def interpolate(vals):
    """Return ordinary coefficients from values on 0,...,d."""
    res = fmpq_poly([])
    fac = fmpq_poly([1])
    for j in range(len(vals)):
        res += fac*fmpq(vals[0],factorial(j))
        fac *= fmpq_poly([-j,1])
        vals=[b-a for a,b in zip(vals,vals[1:])]
    return res


def positive(p):
    """Sufficient sign test on [0,1] using Bernstein coefficients."""
    c=p.coeffs()
    d=p.degree()
    assert c[0] and p(1)
    a=[sum(c[j]*comb(d-j,i-j) for j in range(i+1)) for i in range(d+1)]
    return all(x*c[0]>0 for x in a)


def path(X, V, a, b):
    # V and c1-V nef. Thus 0<=deg_s P_k <= n-k.
    for df, slack, face in zip(X.maps,X.slack,X.faces):
        for j,row in enumerate(df):
            v=V[j]-sum(V[r]*e for r,e in zip(face,row))
            assert 0<=v<=slack[j]
    n=X.n
    vals=[]
    for s in range(1,n+2):
        F,d=X.polynomial([s**v for v in V],cross=True)
        assert d==1
        vals.append(F)
    # Evaluate at s=1,...,n+1 by interpolation in s-1.
    coeff=[]
    for k in range(n+1):
        p=interpolate([q[k] for q in vals])(fmpq_poly([-1,1]))
        assert p.degree()<=n-k and p.denom()==1
        coeff.append(p.numer())
    data=[]
    for s in range(2*n*n+1):
        c=[p(s)*a**k*b**(n-k) for k,p in enumerate(coeff)]
        p, q = fmpz_poly(c), fmpz_poly(c[::-1])
        data.append(p.resultant(q)*p[n]**(n-q.degree()))
    Q=interpolate(data)
    assert Q.denom()==1
    assert positive(Q)
    return fmpz_poly([p[0] for p in coeff]), Q.degree()

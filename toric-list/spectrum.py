"""Simple rightmost, radial and positive-saddle tests for a toric fiber."""
from flint import arb, ctx, fmpq, fmpz_poly
import numpy as np


def saddle_start(B,W):
    """Propose a rational near-minimizer. All proof bounds come afterwards."""
    B = np.array(B,dtype=float)
    t = np.array([float(v) for v in W])
    y = np.linalg.lstsq(B, -np.log(t), rcond=None)[0]
    for _ in range(150):
        x = t*np.exp(B@y)
        b = B.T@x
        if np.max(np.abs(b)) < np.sum(x)*1.e-12:
            break
        step = np.linalg.solve((B.T*x)@B, b)
        for trial in range(70):
            if np.sum(t*np.exp(B@(y-step)))<=np.sum(x)*(1+3.e-15):
                break
            step *= 0.5
        else:
            break
        y -= step
    return [arb(float(v)) for v in y]


def saddle(X,W):
    """Return lower and upper bounds from a balanced subvector and the test point."""
    y = saddle_start(X.B,W)
    values = [arb(a)*sum(x*b for x,b in zip(y,u)).exp() for u,a in zip(X.B,W)]
    total = sum(values)
    # Round down before selecting the cone. Every subsequent subtraction
    # is nonnegative, so the result is a componentwise lower bound.
    scale = 1 << 70
    counts = [int((v*scale).lower().floor().unique_fmpz()) for v in values]
    h = min(range(X.n),key=lambda i:sum(a*x for a,x in zip(X.slack[i],counts)))
    facet = X.faces[h]
    L = X.maps[h]
    for j,i in enumerate(facet):
        drop = sum(x*b[j] for x,b in zip(counts,L))
        assert 0<=drop<=counts[i]
        counts[i] -= drop
    assert all(x>=0 for x in counts)
    assert all(sum(x*b[j] for x,b in zip(counts,X.B))==0 for j in range(X.d))
    low = arb(fmpq(sum(counts),scale))
    return low.lower(), total.upper()


def classify(X,W=None,cross=False,details=False):
    P,den = X.polynomial(W,cross)
    return check(X,P,den,W,details)


def check(X,P,den=1,W=None,details=False):
    r = X.index
    ctx.prec = 100
    if W is None:
        W = [1]*X.m
    S,U = saddle(X,W)
    assert S>0 and U>=S
    # Roots of Q are rth powers of eigenvalues after clearing denominators.
    Q = fmpz_poly(P.coeffs()[X.n%r::r])
    assert P.degree()==X.n and Q.degree()==X.n//r
    roots = Q.complex_roots()
    assert sum(m for z,m in roots)==Q.degree()
    data = []
    for z,m in roots:
        if z==0:
            continue
        assert abs(z)>0
        radius = abs(z).root(r)/den
        if z.imag==0:
            assert z.real>0 or z.real<0
            right = radius if z.real>0 else radius*(arb.pi()/r).cos()
        else:
            assert abs(z.imag)>0
            right = radius*(z.arg()/r).cos()
        data.append((z.imag==0 and z.real>0,radius,right,m))
    positive = [i for i,(real,*_) in enumerate(data) if real]
    winner = max(positive,key=lambda i:float(data[i][1]))
    _,a,_,mult = data[winner]
    assert all(a>data[i][1] for i in positive if i!=winner)
    # The positive critical value is a positive root in this interval.
    marked = [i for i in positive if not(data[i][1]<S or data[i][1]>U)]
    assert len(marked)==1 and data[marked[0]][3]==1
    rest = [row for i,row in enumerate(data) if i!=winner]

    def dominates(k):
        if mult>1 or any(a<row[k] for row in rest):
            return False
        assert all(a>row[k] for row in rest)
        return True

    O = dominates(1)
    SR = dominates(2)
    assert not O or SR
    code = ('O' if O else 'R' if SR else 'C')+('+' if winner==marked[0] else '-')
    if details:
        return code,P,den,(S,U),a
    return code

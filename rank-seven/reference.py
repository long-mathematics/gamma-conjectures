"""Integral Chern moments and Euler forms for classical symplectic quotients.

All computations up to the Gamma operator use exact integers or rationals.
The columns of the chosen basis are normalized as in rank-six/main.tex.
"""
from math import factorial, lcm
from pathlib import Path
from time import monotonic
import sys
import numpy as np
from flint import fmpq, fmpz_mat, arb, acb, arb_mat, acb_mat, ctx
from geometry import Space, inverse
from flags45 import right

start = monotonic()

def status(*args):
    print(round(monotonic()-start,2),*args,flush=True)


def evaluation(X):
    """Specialize identity = sum of divided differences with subword coefficients."""
    n, N = X.n, X.hdim
    step = {}
    for i in range(n):
        for j,w in enumerate(X.W):
            other = inverse(right(inverse(w),i))
            k = X.at.get(other)
            if k is not None and X.h[k]==X.h[j]+1:
                step[i,j] = k
    E = []
    for w in X.W:
        v = X.W[0]
        parts = []
        for i in X.words[w]:
            b = 2*v[i] if i==n-1 else v[i]-v[i+1]
            assert b
            parts.append((i,b))
            v = right(v,i)
        assert v==w
        values = {0:1}
        for i,b in reversed(parts):
            for j,t in list(values.items()):
                k = step.get((i,j))
                if k is not None:
                    values[k]=values.get(k,0)-b*t
        E.append([values.get(j,0) for j in range(N)])
    E = fmpz_mat(E)
    assert E.is_lower_triangular()
    D, den = E.inv().numer_denom()
    assert (D*E) == fmpz_mat(N,N,[den if i==j else 0 for i in range(N) for j in range(N)])
    return E, D, den


def tangent(X,w):
    if hasattr(X, "tangent"):
        return X.tangent(w)
    x,y = w[:X.k], w[X.k:]
    roots = [i+j for p,i in enumerate(x) for j in x[p:]]
    roots.extend(i+s*j for i in x for j in y for s in (1,-1))
    assert len(roots)==X.dim and all(roots) and sum(roots)==X.r*sum(x)
    return roots


def gen(X, w, coefficients, unit):
    """Expand exp(sum_k coefficients[k] * p_k * t^k/k)."""
    weights = tangent(X,w)
    v = [0]+[coefficients[j]*sum(t**j for t in weights) for j in range(1,X.dim+1)]
    b = [unit]
    for j in range(1,X.dim+1):
        b.append(sum(v[i]*b[j-i] for i in range(1,j+1))/j)
    return b


def pieces(X, D):
    return [(j,fmpz_mat([D[i] for i,d in enumerate(X.h) if d==j])) for j in range(X.dim+1)]


def moments(X, D, den, freq):
    """Rows d of the ordinary character multiplied by d!, where d is codimension."""
    N = X.hdim
    degree = X.dim
    assert freq.shape == (N,N,257) and np.min(freq)>=0
    # Evaluate powers at all fixed points, then extract with the divided differences.
    exps = fmpz_mat([[e**j for e in range(-128,129)] for j in range(degree+1)])
    data = [[] for _ in range(degree+1)]
    for v in range(N):
        m = exps * fmpz_mat(freq[v].tolist()).transpose()
        for j, row in enumerate(m.tolist()):
            data[j].append(row)
    C = []
    for j, part in pieces(X, D.tolist()):
        group = part * fmpz_mat(data[j])
        quotient = group / den
        assert quotient*den == group
        C.extend(quotient.tolist())
        data[j].clear()
    return fmpz_mat(C)


def action(X, E, D, den, values, balls=False):
    """Matrix for cup product, taking one homogeneous part for each degree jump."""
    h = X.h
    out = []
    rows = E.tolist()
    trans = pieces(X,D.tolist())
    if not balls:
        scale = lcm(*(int(t.q) for row in values for t in row))
        values = [[(scale*t).p for t in row] for row in values]
    for j, part in trans:
        size = h.index(j+1) if j<X.dim else X.hdim
        data = [[a[i]*b[j-h[i]] for i in range(size)] for a,b in zip(rows,values)]
        if balls:
            M = arb_mat(part)*arb_mat(data)
        else:
            M = part*fmpz_mat(data)
        out.extend([row+[0]*(X.hdim-size) for row in M.tolist()])
    if balls:
        return arb_mat(out)/arb(den)
    return fmpz_mat(out),scale*den


def exact(X, E, D, den, C):
    """Hirzebruch-Riemann-Roch and the Plucker twist before and after elimination."""
    d, N = X.dim, X.hdim
    c = [0,fmpq(1,2)]+[-fmpq.bernoulli(j)/factorial(j) for j in range(2,d+1)]
    td = [gen(X,w,c,fmpq(1)) for w in X.W]
    num,s = action(X,E,D,den,td)
    # Write all characters and the twist over the common denominator d!.
    f = factorial(d)
    Y = fmpz_mat([[t*(f//factorial(h)) for t in row] for row,h in zip(C.tolist(),X.h)])
    Z = fmpz_mat([[(-1)**h*t for t in row] for row,h in zip(Y.tolist(),X.h)])
    dual = Z.tolist()
    left = fmpz_mat([dual[i] for i in X.dual]).transpose()
    Y0 = left*num*Y
    G0 = Y0/(s*f*f)
    assert G0*(s*f*f) == Y0
    # Solve for the twist by using the nilpotent divisor.
    B = Y
    for j in range(d,0,-1):
        # d!, (d-1)!,... form integer scale factors in Horner's formula.
        B = factorial(d)//factorial(j-1)*Y + X.H*B
    # B = d! exp(H) Y.
    Z1 = left*num*B
    G1 = Z1/(s*f**3)
    assert G1*(s*f**3)==Z1
    status('integral RR')
    perm,lower,diag,upper = G0.fflu()
    assert perm.is_one() and diag.is_one() and lower*upper==G0
    assert all(upper[i,i]==lower[i,i]==1 for i in range(N))
    P = fmpz_mat(upper.inv(integer=True).transpose().tolist()[::-1]).transpose()
    G = P.transpose()*G0*P
    assert G.is_upper_triangular() and all(G[i,i]==1 for i in range(N))
    L = G.inv(integer=True)*P.transpose()*G1*P
    assert L.transpose()*G*L == G and Y*P*L*f==B*P
    return G,L,C*P


def frame(X,E,D,den,C):
    """Apply the Gamma class to the normalized Chern moments."""
    F = X.dim
    coeff = [0,-arb.const_euler()]+[(-1)**j*arb(j).zeta() for j in range(2,F+1)]
    values = [gen(X,w,coeff,arb(1)) for w in X.W]
    gam = action(X,E,D,den,values,True)
    scales = [(2*arb.pi())**(j-arb(F)/2)*(-1)**(j//2)/factorial(j) for j in range(F+1)]
    rows = C.tolist()
    both = []
    for b in (0,1):
        idx = [i for i,d in enumerate(X.h) if d%2==b]
        y = arb_mat([[z*scales[X.h[i]] for z in rows[i]] for i in idx])
        both.append((arb_mat([[row[i] for i in idx] for row in gam.tolist()])*y).entries())
    return acb_mat(X.hdim,X.hdim,[acb(a,b) for a,b in zip(*both)])


def sparse(M):
    return [{str(i+1):int(t) for i,t in enumerate(row) if t}
            for row in M.transpose().tolist()]


def build(X, freq, want_gamma=True):
    E,D,q=evaluation(X)
    status('evaluation', X.n, X.k, 'denominator', q)
    C=moments(X,D,q,freq)
    status('moments')
    G,L,Cref=exact(X,E,D,q,C)
    status('normalized')
    g=frame(X,E,D,q,Cref) if want_gamma else None
    return G,L,g


if __name__=='__main__':
    import json
    if not __debug__:
        raise SystemExit('Enable assertions.')
    folder=Path(sys.argv[1])
    ctx.prec=800
    for arg in sys.argv[2:]:
        n,k=map(int,arg.split(','))
        X=Space(n,k)
        freq=np.load(folder/f'weights{n}-{k}.npy',mmap_mode='r')
        E,D,q=evaluation(X)
        status('evaluation',n,k,q)
        C=moments(X,D,q,freq)
        status('moments')
        G,L,Cref=exact(X,E,D,q,C)
        status('normalized')
        rec=dict(euler=sparse(G),twist=sparse(L),moments=sparse(Cref))
        if n==6:
            seen=json.loads((Path(__file__).resolve().parents[1]/'rank-six'/f'ig{k}.json').read_text())
            for key in ('euler','twist'):
                assert seen[key]==rec[key],key
            status('matches rank six')
        (folder/f'ref{n}-{k}.json').write_text(json.dumps(rec,separators=(',',':')))

"""Exploit the index grading to reduce the exterior eigensystem to one sector."""
from math import gcd
from itertools import pairwise
from flint import acb, arb, acb_poly, acb_mat, ctx, fmpz_mat
from geometry import Space


def cis(t):
    return acb(0,t).exp()


def base_roots(X,center):
    P,m = X.profile()
    r = X.r
    assert P[0] and P.gcd(P.derivative()).degree()==0
    roots = acb_poly(list(P)).roots(tol=arb(2)**(32-ctx.prec),maxprec=ctx.prec*4)
    assert len(roots)==P.degree()
    t = cis(center)
    poles = []
    for y in roots:
        assert abs(y)>0
        # Factor out a known sign to keep the ball off the root branch cut.
        z = (-y).root(r)*cis(arb.pi()/r) if y.real<0 else y.root(r)
        cand = [z*cis(2*j*arb.pi()/r) for j in range(r)]
        v, = [x for x in cand if abs((x/t).arg())<arb.pi()/r]
        assert (v**r).overlaps(y)
        poles.append(v)
    return poles,m


def setup(X,center,phase):
    """Columns of S_j in degree j mod r are the exterior seeds plus a kernel basis.

    The other eigenvectors result from multiplying row j by omega**(-a*j).
    No normalization of the rotated copies is needed to apply the resolvent.
    """
    N, r, F, h = X.hdim, X.r, X.dim, X.h
    assert abs(center-phase)<arb.pi()/r
    base,m = base_roots(X,center)
    d=cis(phase)
    base.sort(key=lambda z:-float((z/d).imag))
    s=len(base)
    omega=[cis(2*a*arb.pi()/r) for a in range(r)]
    poles = [z*u for z in omega for u in base]
    assert len(poles)+m==N and all(0<abs(z)<90 for z in poles)
    if isinstance(X, Space) and X.n == 7 and X.k in (3, 4, 5, 6) and not hasattr(X, "kind"):
        assert all(abs(z) < 50 for z in poles)
    heights = sorted([(z/d).imag for z in poles]+[arb(0)],key=float)
    gap = min((b-a for a,b in pairwise(heights)),key=float)
    assert all(b-a>arb('1e-12') for a,b in pairwise(heights))
    P,_=X.profile()
    B = X.Ar[0]
    for op in X.Ar[1:]:
        B = op*B
    unit = fmpz_mat(B.ncols(),1)
    if hasattr(X, 'cyclic_input'):
        unit = fmpz_mat([[x] for x in X.cyclic_input])
    else:
        unit[0,0]=1
    e = B*unit
    H = [e]
    for a in list(P)[-2:0:-1]:
        H.append(B*H[-1]+a*e)
    assert (B*H[-1]+P[0]*e).is_zero()
    assert len(H)==s
    q = [u**r for u in base]
    V = [acb_mat(fmpz_mat([v.entries() for v in H]).transpose()) *
         acb_mat([[u**i for u in q] for i in reversed(range(s))])]
    reciprocals = [1/u for u in base]
    for a in X.Ar[:-1]:
        y = acb_mat(a)*V[-1]
        V.append(acb_mat([[v*t for v,t in zip(row,reciprocals)] for row in y.tolist()]))
    lookup = {i:(b,j) for b,block in enumerate(X.blocks) for j,i in enumerate(block)}
    def row(i):
        b,j=lookup[i]
        return [V[b][j,a] for a in range(s)]
    rows=[row(i) for i in range(N)]
    weights=getattr(X, 'dual_weights', None)
    def square(t):
        if weights is None:
            return sum(rows[i][t]*rows[X.dual[i]][t] for i in range(N))
        return sum(rows[i][t]*rows[X.dual[i]][t]*weights[i] for i in range(N))
    norms=[square(t) for t in range(s)]
    assert all(abs(z)>0 for z in norms)
    root=[acb(0,1)*(-z).sqrt() if z.real<0 else z.sqrt() for z in norms]
    scale=[1/z for z in root]
    for i,v in enumerate(rows):
        rows[i]=[a*b for a,b in zip(v,scale)]
    assert all(square(t).contains(1)
               for t in range(s))
    # Complete each degree separately. The integer kernel from FLINT can have a
    # large common multiplier, which is removed to improve interval bounds.
    S,C=[],[]
    chain = getattr(X, 'chain', ())
    if chain:
        assert len(chain)==2 and X.chain_scale>0
        assert len(X.blocks[0])==len(X.blocks[1])==s+1
    for j,indices in enumerate(X.blocks):
        ker,nker = X.Ar[j].nullspace()
        assert nker+s+int(j==0 and bool(chain))==len(indices)
        v=[]
        for t in range(nker):
            col=[int(ker[l,t]) for l in range(len(indices))]
            g=gcd(*col)
            assert g>0
            v.append([z//g for z in col])
        if v:
            v = fmpz_mat(v).lll().tolist()
        if j<len(chain):
            v = [[acb(t)/X.chain_scale for t in chain[j]]]
        block = acb_mat([rows[i] + [col[a] for col in v] for a,i in enumerate(indices)])
        S.append(block)
        muS = acb_mat([[z*(2*h[i]-F)/2 for z in row] for i,row in zip(indices,block.tolist())])
        cj = block.solve(muS)
        assert (block*cj).overlaps(muS)
        C.append(cj)
    for j in range(r):
        a = acb_mat(X.Ar[j])*S[j]
        for i,l in enumerate(X.blocks[(j+1)%r]):
            assert all(a[i,t].overlaps(base[t]*rows[l][t]) for t in range(s))
            if chain and j==0:
                assert a[i,s].overlaps(S[1][i,s])
            else:
                assert all(a[i,t].contains(0) for t in range(s,a.ncols()))
    # Multiplication by mu has zero diagonal at each simple pole.
    assert all(sum(c[i,i] for c in C).contains(0) for i in range(s))
    return poles+[acb(0)]*m, S, C, omega, gap


def unpack(X, S, C, omega, want_frame=False):
    """Convert back to the (unscaled) orbit basis for bounds and direct checks."""
    N,r=X.hdim,X.r
    s=X.profile()[0].degree()
    m=N-r*s
    std=[(a,t) for a in range(r) for t in range(s)]
    extra=[(j,t) for j,b in enumerate(X.blocks) for t in range(s,len(b))]
    assert len(extra)==m
    if want_frame:
        frame=[None]*N
        for j,b in enumerate(X.blocks):
            for l,i in enumerate(b):
                frame[i]=[omega[-j*a%r]*S[j][l,t] for a,t in std]
                frame[i]+=[S[j][l,t] if j==v else 0 for v,t in extra]
        V=acb_mat(frame)
    else:
        V=None
    fourier=acb_mat([[omega[a*j%r]/r for j in range(r)] for a in range(r)])
    table=fourier*acb_mat([[b[i,l] for i in range(s) for l in range(s)] for b in C])
    for i in range(s):
        assert table[0,i*s+i].contains(0)
        table[0,i*s+i]=0
    mat=[]
    for a,t in std:
        row=[table[(a-p)%r,t*s+q] for p,q in std]
        row+=[omega[a*j%r]*C[j][t,l]/r for j,l in extra]
        mat.append(row)
    for j,t in extra:
        row=[C[j][t,l]*omega[-j*p%r] for p,l in std]
        row+=[C[j][t,l] if j==v else acb(0) for v,l in extra]
        mat.append(row)
    return V,acb_mat(mat)


if __name__=='__main__':
    import sys
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ctx.prec=1600
    for arg in sys.argv[1:]:
        n,k=map(int,arg.split(','))
        X=Space(n,k)
        U,S,C,omega,gap=setup(X,arb('0.07215'),arb('0.19288'))
        V,c=unpack(X,S,C,omega)
        print(n,k,'gap',float(gap),'norm',float(max(sum(abs(x) for x in row) for row in c.tolist())),
              'prec',min(z.rel_accuracy_bits() for b in C for z in b.entries() if abs(z)>1e-40),flush=True)

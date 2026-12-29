"""Compare the first real displacements at tuned pair projections."""
import argparse
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

from flint import arb, ctx, fmpq, fmpz_poly

from inputs import read
from segment import segment
from shelling import Fan
from spectrum import saddle_start


def minimum(X,i,j):
    """Balanced lower bound in the projected lattice and evaluation upper bound."""
    t=next(k for k,f in enumerate(X.faces) if i in f)
    p=X.faces[t].index(i)
    B=[v[:p]+v[p+1:] for k,v in enumerate(X.maps[t]) if k not in (i,j)]
    y=saddle_start(B,[1]*len(B))
    terms=[sum(a*b for a,b in zip(y,v)).exp() for v in B]
    denom=1<<65
    A=[int((v*denom).lower().floor().unique_fmpz()) for v in terms]
    slop=[sum(a*v for a,v in zip(A,c)) for c in zip(*B)]
    for l,v in enumerate(slop):
        A[B.index(tuple(int(k==l) for k in range(X.d-1)))]-=v
    scale=max([arb(1)]+[arb(a)/v for a,v in zip(A,terms)]).upper()
    assert min(A)>0 and not any(sum(a*v for a,v in zip(A,c)) for c in zip(*B))
    lower=(arb(sum(A))/scale).lower()
    upper=sum(terms).upper()
    assert 0<lower<=upper
    return lower,upper


def supports(X,i,j):
    """Group the special facets by their even circuits."""
    E=defaultdict(list)
    for k,(F,L) in enumerate(zip(X.faces,X.maps)):
        if i in F or j in F:
            continue
        c=L[i]
        assert not sum(c) and max(map(abs,c))==1
        if sum(a>0 for a in c)%2==0:
            R=tuple(v for v,a in zip(F,c) if a)
            E[R].append(k)
    return E


def narrow(X,E):
    """Width of the polar segment in dimension five."""
    count=0
    for R,fs in E.items():
        assert len(R)==4 and len(fs)==2
        a,b=fs
        p,=set(X.faces[a])-set(R)
        q,=set(X.faces[b])-set(R)
        assert X.maps[a][q][X.faces[a].index(p)]==-1
        ell=X.slack[a][q]
        assert ell==X.slack[b][p] and ell>=1
        count+=int(ell==1)
    return count


def translate(R,m):
    """First nonzero coefficient in t for eps=t^2, x=4i*t+t^2*y."""
    # Terms of order l have phase i^l up to sign.
    C=defaultdict(Counter)
    for r,U in enumerate(R):
        for k,z in enumerate(U.coeffs()):
            if z:
                for h in range(k+1):
                    C[2*r+k+h][h]+=int(z)*comb(k,h)*4**(k-h)*(-1)**(r+h)
    for l,c in sorted(C.items()):
        P=fmpz_poly([c[k] for k in range(max(c)+1)])
        if P:
            assert P.degree()==m
            return P
    raise AssertionError('no translated term')


def roots(P):
    L=P.complex_roots()
    assert sum(m for z,m in L)==P.degree()
    return L


def classify(X,i,j,E,exe):
    V=[int(k not in (i,j)) for k in range(X.m)]
    P=segment(X,V,exe,max_slope=16)
    n=X.n
    T=fmpz_poly([2,1])
    R=[fmpz_poly([p[r] for p in P])(T) for r in range(max(p.degree() for p in P)+1)]
    L=min(k for k in range(n+1) if R[0][k])
    assert L>0
    terms=[(r,k) for r,t in enumerate(R) for k,x in enumerate(t) if x]
    speed=min([fmpq(1)]+[fmpq(r,L-k) for r,k in terms if k<L])
    assert speed>0
    width=narrow(X,E) if X.d==5 else 0
    other=[]
    fast=0
    if speed<1:
        B=fmpz_poly([R[int(speed*(L-k))][k] if
                     (speed*(L-k)).denominator==1 and int(speed*(L-k))<len(R) else 0
                     for k in range(L+1)])
        assert B.degree()==L
        fast=L-min(k for k in range(L+1) if B[k])
        if X.d==5:
            assert width>0 and fast==3*width and speed==fmpq(2,3)
            cubic=fmpz_poly([-27,0,0,4])
            assert B*4**width==(cubic**width).left_shift(L-fast)*B[L]
        if any(z.real>0 for z,_ in roots(B)):
            return 'faster-'+str(speed),fast
        # Check the only remaining type of faster splitting on this list.
        assert speed==fmpq(1,2) and fast%2==0
        factor=fmpz_poly([16,0,1])**(fast//2)
        assert B==factor.left_shift(L-fast)*B[L]
        other=roots(translate(R,fast//2))
    assert not width
    h=min(r+k for r,k in terms)
    A=fmpz_poly([R[h-k][k] if h-k<len(R) else 0 for k in range(h+1)])
    assert A.degree()==L-fast
    lower,upper=minimum(X,i,j)
    Z=roots(A)
    winner,=[z for z,m in Z if z.imag==0 and not(z.real>upper or z.real<lower)]
    assert next(m for z,m in Z if z is winner)==1
    rest=[z.real for z,m in Z if z is not winner]+[z.real for z,m in other]
    typ='imaginary' if fast else 'linear'
    if any(a>upper for a in rest):
        return 'failure-'+typ,fast
    assert all(a<lower for a in rest)
    return 'Gamma-'+typ,fast


def run(folder,d,part,exe):
    ctx.prec=120
    fans=read(folder,d)
    for k in sorted(fans):
        if k%part[1]!=part[0]:
            continue
        X=Fan([d,k,*fans[k]])
        lookup={tuple(v):i for i,v in enumerate(X.B)}
        for i,b in enumerate(X.B):
            j=lookup.get(tuple(-a for a in b),-1)
            if j<i:
                continue
            E=supports(X,i,j)
            if E:
                tag,fast=classify(X,i,j,E,exe)
                print(d,k,i,j,tag,fast,flush=True)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('dimension',type=int,choices=(4,5,6))
    ap.add_argument('--exe',type=Path)
    ap.add_argument('--part',type=int,nargs=2,default=[0,1])
    args=ap.parse_args()
    a,b=args.part
    assert 0<=a<b
    run(args.folder,args.dimension,(a,b),args.exe)

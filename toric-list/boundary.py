"""Certificates for an exceptional sheaf on an invariant orbit closure."""
from functools import cache
from itertools import combinations
from math import comb, floor
from pathlib import Path
import json
import sys

from flint import arb, ctx, fmpq, fmpq_poly, fmpz_poly

from path import interpolate
from shelling import Fan
from spectrum import check as classify_polynomial


def lifts(X,V):
    """Generators of the sign cones in degree space, with E and c1 degrees."""
    for slack,F,L in zip(X.slack,X.faces,X.maps):
        cols=[]
        for j,row in enumerate(L):
            if j in F:
                continue
            e=[0]*X.m
            e[j]=1
            for k,t in zip(F,row):
                e[k]=-t
            d=sum(e)
            assert d==slack[j]>0
            cols.append((sum(a*b for a,b in zip(e,V)),d,tuple(e)))
        yield cols


def star(X,S):
    ids=[t for t,F in enumerate(X.faces) if all(a in F for a in S)]
    assert ids and len(S)==len(set(S)) and S
    cover={a for t in ids for a in X.faces[t]}
    N=tuple(a for a in range(X.m) if a not in cover)
    J=tuple(sorted(cover-set(S)))
    return ids,N,J


def geometry(X,S,V):
    ids,N,J=star(X,S)
    assert N and J and len(V)==X.m
    assert all(V[j]>0 if j in N else V[j]==0 for j in range(X.m))
    # For each nonempty subset I of S, -K_D + sum_{i in I} D_i|_D
    # is ample by the slack test in the quotient fan.
    for t in ids:
        F,L=X.faces[t],X.maps[t]
        for k in J:
            if k in F:
                continue
            h=[L[k][F.index(j)] for j in S]
            assert sum(h)%2==0
            slack=1-sum(L[k][F.index(j)] for j in F if j in J)
            assert slack>0
            for r in range(1,len(S)+1):
                assert all(slack-sum(part)>0 for part in combinations(h,r))
    for col in lifts(X,V):
        assert all(0<=a<=d for a,d,row in col)
    F=X.faces[ids[0]]
    L=X.maps[ids[0]]
    # The half determinant is represented by minus this divisor.
    return tuple(sum(L[j][F.index(k)] for k in S)//2
                 if j in J else 0 for j in range(X.m))


def coefficients(X,V,cross=False):
    n=X.n
    slope=max(fmpq(a,d) for col in lifts(X,V) for a,d,row in col)
    assert 0<slope<=1
    m=int(n*slope)
    vals=[]
    for s in range(1,m+2):
        p,d=X.polynomial([s**i for i in V],cross=cross)
        assert d==1
        vals.append(p)
    coeff=[]
    for k in range(n+1):
        p=interpolate([q[k] for q in vals])(fmpq_poly([-1,1]))
        assert p.degree()<=int((n-k)*slope) and p.denom()==1
        coeff.append(p.numer())
    return coeff


def nonnegative(p):
    # Test on [0,1] after s=1/(1+v).
    u=fmpz_poly([1,1])
    z=fmpz_poly(p.coeffs()[::-1])(u)
    return min(z.coeffs(),default=0)>=0


def positive_on_interval(f,depth,strict=False):
    """Test nonnegativity by subdivision at dyadic points."""
    if strict and (f(0)<=0 or f(1)<=0):
        return False
    if nonnegative(f):
        return True
    if not depth:
        return False
    h=fmpz_poly([v*2**(f.degree()-k) for k,v in enumerate(f.coeffs())])
    return (h(1)>=0 and positive_on_interval(h,depth-1,strict)
            and positive_on_interval(h(fmpz_poly([1,1])),depth-1,strict))


def separate(coeff,a,b):
    """Certify nonvanishing along a constant or moving vertical line."""
    n=len(coeff)-1
    if isinstance(a,list):
        a0,a1=a
        a=fmpz_poly([a0,a1-a0])
    else:
        a0=a1=a
    assert a0>0 and a1>0 and b>0
    powers=[a**k for k in range(n+1)]
    d=[coeff[i]*b**(n-i) for i in range(n+1)]
    p=[sum(d[i]*comb(i,k)*powers[i-k]
           for i in range(k,n+1)) for k in range(n+1)]
    assert p[0](0)*p[0](1)>0
    for k in range(n+1):
        q=sum(p[i]*p[2*k-i]*(1 if i==k else 2)*(1 if (i-k)%2==0 else -1)
              for i in range(max(0,2*k-n),k+1))
        # For the y^0 coefficient we must exclude zeros, even at breakpoints.
        assert positive_on_interval(q,5,strict=(k==0))


@cache
def majorant(l,h):
    """An affine upper bound for -x log|x| on the rational interval [l,h]."""
    def value(u):
        return -arb(u)*arb(abs(u)).log() if u else arb(0)
    if l==h:
        return arb(0), value(l)
    if h<=0:
        a=(value(h)-value(l))/arb(h-l)
        return a,value(l)-a*arb(l)
    t=arb((max(l,0)+h)/2)
    a=-1-t.log()
    b=t
    if l<0:
        q=(value(l)-a*arb(l)).upper()
        b=max(b.upper(),q)
    return a,b


def entropy(X,S,V,R,limit=1000000):
    ids,N,J=star(X,S)
    nodes=safe=best=0
    H=arb(R).log()

    def visit(P,depth):
        nonlocal nodes,best,safe
        nodes+=1
        best=max(best,depth)
        T=list(zip(*P))
        if all(max(T[i])<0 for i in S) and all(min(T[j])>0 for j in J):
            assert all(all(y==0 for y in T[k]) for k in N)
            safe+=1
            return
        L=[majorant(min(z),max(z)) for z in T]
        if all(sum(a*arb(z)+b for (a,b),z in zip(L,row))<H for row in P):
            return
        if len(P)==1 or depth>90 or nodes>limit:
            raise ArithmeticError(("entropy unresolved",X.key,nodes,depth))
        u,v=max(combinations(range(len(P)),2),
                key=lambda l:sum((x-y)**2 for x,y in zip(P[l[0]],P[l[1]])))
        mid=tuple((x+y)/2 for x,y in zip(P[u],P[v]))
        for k in (u,v):
            visit(P[:k]+(mid,)+P[k+1:],depth+1)

    faces={tuple(sorted(tuple(fmpq(z,d) for z in row)
                       for a,d,row in col if not a)) for col in lifts(X,V)}
    for f in sorted(faces):
        if f:
            visit(f,0)
    assert safe
    return nodes,safe,best


def reduce_rays(X):
    F=X.faces[0]
    return [list(F),[list(v) for j,v in enumerate(X.maps[0]) if j not in F]]


def restore(d,j,record):
    """Recover the rays in a marked cone basis, then traverse the dual graph."""
    from flint import fmpz_mat
    F,other=record
    m=len(F)+len(other)
    assert len(F)==d and len(set(F))==d
    F=tuple(F)
    it=iter(other)
    B=[[int(k==i) for k in F] if i in F else next(it)
       for i in range(m)]
    M=fmpz_mat(B)
    P=[]
    todo=[F]
    seen={F}
    while todo:
        face=todo.pop()
        A=fmpz_mat([B[i] for i in face])
        assert abs(A.det())==1
        V=A.inv(integer=True)
        if (A*V)[0,0]<0:
            V=-V
        P.append([-int(sum(row)) for row in V.tolist()])
        L=(M*V).tolist()
        delta=[1-int(sum(row)) for row in L]
        for k in range(d):
            r=min((i for i,row in enumerate(L) if row[k]==-1),
                  key=delta.__getitem__)
            nxt=tuple(sorted(face[:k]+(r,)+face[k+1:]))
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return Fan([d,j,B,P])


def replay(d,entry,raw=None):
    j,S,V,a,b,u,v,rays=entry
    if raw is not None:
        assert reduce_rays(Fan([d,j,*raw[j]]))==rays
    X=restore(d,j,rays)
    assert len(S)==len(set(S))
    half=geometry(X,S,V)
    coeff=coefficients(X,V,cross=True)
    P=fmpz_poly([f(1) for f in coeff])
    Q=fmpz_poly([f(0) for f in coeff])
    code,_,_,_,leader=classify_polynomial(X,P,details=True)
    a1=a[1] if isinstance(a,list) else a
    assert code in ("O-","R-") and leader*b>a1
    assert sum(int(m) for z,m in P.complex_roots() if z.real*b>a1)==1
    assert all(z.real*b>a1 or z.real*b<a1 for z,m in P.complex_roots())
    separate(coeff,a,b)
    assert any(z.real*v>u for z,m in Q.complex_roots())
    R=fmpq(u,v)
    count,safe,depth=entropy(X,S,V,R)
    print(j,code,"rank",X.n,"face",*S,"half",*half,
          "cells",count,"interior",safe,"depth",depth,flush=True)


def read_cases(d):
    data=json.loads(Path(__file__).with_name("boundary%d.json"%d).read_text())
    from table import witness_list
    flags=witness_list(Path(__file__).with_name("witnesses.csv"))
    extra=[]
    if d==6:
        extra=[v[0] for v in json.loads(Path(__file__).with_name("dual6.json").read_text())]
    assert sorted([v[0] for v in data]+extra)==sorted(j for (k,j),(n,r,code,W) in flags.items()
                                      if d==k and code in ("O-","R-"))
    return data


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    from inputs import read
    ctx.prec=100
    d=int(sys.argv[1])
    raw=read(Path(sys.argv[2]),d) if len(sys.argv)>2 else None
    for entry in read_cases(d):
        replay(d,entry,raw)
    print("all checked in dimension",d)

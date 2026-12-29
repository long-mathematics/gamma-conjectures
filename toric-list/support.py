"""Exact exceptionality checks for unions and intersections of invariant divisors."""
from functools import lru_cache
from itertools import combinations, product
from math import factorial

from flint import fmpq_mat, fmpz_mat
from boundary import star
from six import subsets


def maxima(A):
    """Inclusion-maximal bit sets, sorted."""
    seen=[]
    for t in sorted(set(A),key=lambda x:-x.bit_count()):
        if all(x&t!=t for x in seen):
            seen.append(t)
    return tuple(sorted(seen))


@lru_cache(maxsize=200000)
def contractible(F):
    """Sufficient recursive test. Treat the empty realization as a failure."""
    if not F or F==(0,):
        return False
    if len(F)==1:
        return True
    a=F[0]
    b=0
    for f in F:
        a&=f
        b|=f
    if a:
        return True
    while b:
        x=b&-b
        b-=x
        link=tuple(f-x for f in F if f&x)
        if contractible(link) and contractible(maxima(f&~x for f in F)):
            return True
    return False


def restriction(X,S,I):
    """Represent sum of D_i for i in I on the orbit closure of S."""
    assert set(I)<=set(S)
    ids,_,J=star(X,S)
    t=ids[0]
    F,L=X.faces[t],X.maps[t]
    T=[F.index(k) for k in F if k not in S]
    rays=[[L[j][v] for v in T] for j in J]
    coef=[-sum(L[j][F.index(k)] for k in I) for j in J]
    facets=[sum(1<<j for j,l in enumerate(J) if l in X.faces[i]) for i in ids]
    assert len(J)>len(T)>0
    return rays,coef,facets


def vanish(X,S,I):
    """Exclude all possibly non-acyclic negative supports by linear relations."""
    rays,coef,facets=restriction(X,S,I)
    d=len(rays[0])
    m=len(rays)
    possible={t for t in range(1<<m)
              if not contractible(maxima(f&t for f in facets))}
    R=fmpz_mat(rays)
    for U in combinations(range(m),d):
        B=fmpz_mat([rays[i] for i in U])
        det=abs(int(B.det()))
        if not det:
            continue
        M=R*(B.inv()*det)
        for j in range(m):
            if j in U:
                continue
            v=[0]*m
            v[j]=det
            for k,i in enumerate(U):
                v[i]=-int(M[j,k])
            assert all(sum(a*b for a,b in zip(v,c))==0 for c in zip(*rays))
            p=sum(1<<l for l,x in enumerate(v) if x>0)
            n=sum(1<<l for l,x in enumerate(v) if x<0)
            a=sum(x*y for x,y in zip(v,coef))
            if a<sum(-x for x in v if x<0):
                possible={t for t in possible if t&p or t&n!=n}
            if -a<sum(x for x in v if x>0):
                possible={t for t in possible if t&n or t&p!=p}
            if not possible:
                return
    raise AssertionError((X.key,S,I,sorted(possible)))


def geometry(X,groups):
    """Require disjoint groups in a single cone. Return minus the half determinant."""
    S=tuple(k for t in groups for k in t)
    assert groups and all(groups) and all(0<=i<X.m for i in S)
    ids,N,_=star(X,S)
    components=list(product(*groups))
    N=[k for k in N if all(X.first((k,)+F)<0 for F in components)]
    F,L=X.faces[ids[0]],X.maps[ids[0]]
    u=[sum(row[F.index(i)] for i in S) if j not in F and j not in N else 0
       for j,row in enumerate(L)]
    assert all(v%2==0 for v in u)
    for tup in product(*(subsets(G) for G in groups)):
        W=tuple(k for t in tup for k in t)
        for I in subsets(tup):
            D=tuple(k for t in I for k in t)
            vanish(X,W,D)
    return [v//2 for v in u]


def character(q,groups):
    """Factorial-scaled ordinary Chern character from the Koszul resolution."""
    v=fmpq_mat(q.n,1)
    v[0,0]=1
    for S in groups:
        D=sum((q.div[i] for i in S),fmpz_mat(q.n,q.n))
        p=fmpq_mat(q.n,1)
        r=D*v
        for k in range(1,q.d+1,2):
            p+=r/factorial(k)/2**(k-1)
            r=D*(D*r)
        v=p
    out=[x*factorial(h) for x,h in zip(v.entries(),q.deg)]
    assert any(out) and all(x.denominator==1 for x in out)
    return out

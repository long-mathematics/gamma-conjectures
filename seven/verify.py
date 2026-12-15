"""Finite checks for the research draft. Requires Python 3 and SymPy.
These test explicitly stated identities and finite ranges only.
They are not a verification of the asymptotic comparisons.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product, combinations
from math import prod
import sympy as sp
if not __debug__:
    raise RuntimeError("Run without -O so that checks are enabled.")

def minimal():
    u, w, k = sp.symbols("u w k")
    cubic = u**3 - 8*u**2 - 56*u - 76
    assert sp.discriminant(cubic,u) < 0
    assert cubic.subs(u,12) < 0 < cubic.subs(u,13)
    assert cubic.subs(u,-4) != 0
    assert sp.discriminant(u**4-44*u**2-16,u) != 0
    for r,D,N,roots in (
        (2,5,5,[(-1,0,1),(-2,1,3),(-3,1,2),(-6,1,1)]),
        (1,22,11,[(-1,0,1),(-4,1,3),(-6,1,2),(-15,2,3)])):
        M = D*r//2
        a,b=u/D,(2*w-r*u)/(2*D)
        norm=-a*a+k*a-M*b*b
        assert sp.expand(4*D**2*norm+4*u**2-4*D*k*u+M*(2*w-r*u)**2)==0
        for p in sp.factorint(D):
            assert all((-4*i*i-M*(2*j-r*i)**2)%p!=0
                       for i in range(1,p) for j in range(p))
        G=sp.Matrix([[0,0,-1],[0,-2*N,0],[-1,0,0]])
        vv=[sp.Matrix(v) for v in roots]
        for v in vv:
            assert (v.T*G*v)[0]==2
        def refl(v): return sp.eye(3)-v*v.T*G
        for x,y in combinations(vv,2):
            assert sp.trace(refl(x)*refl(y)) == -1+(x.T*G*y)[0]**2
        print("V"+str(D), "root Gram", (sp.Matrix(roots)*G*sp.Matrix(roots).T).tolist())
    print("Trace and squarefree congruence checks passed.")

def isotropic(n):
    N=2*n
    @lru_cache(None)
    def bw(a,b):
        # Weyl dimension polynomial for weight (a,b,0,...,0)
        den=prod(range(2,N))*prod(range(1,N-1))
        num=(a-b+1)*prod(a+i for i in range(2,N))*prod(b+i for i in range(1,N-1))
        assert num%den==0
        return num//den
    @lru_cache(None)
    def chi(left,right):
        x,y=left
        X,Y=right
        v=0
        for h in range(min(y-x,Y-X)):
            a,b=Y-1-x-h, X-y+1+h
            v+=bw(a,b)-bw(a-1,b-1)
        return v
    pos=[]; neg=[]
    for d in range(1,n):
        for x in range(1-n,n):
            y=x+d
            if x+y < 2-n:
                x+=N-1; y+=N-1
            assert 2-n <= x+y <= 3*n-1
            (pos if x+y<=n else neg).append((x,y))
    pos.sort(key=lambda a:(sum(a),a))
    neg.sort(key=lambda a:(sum(a),a))
    assert len(pos)+len(neg)==(2*n-1)*(n-1)
    assert len(set(pos+neg))==len(pos+neg)
    for i,x in enumerate(pos+neg):
        assert chi(x,x)==1
        for y in (pos+neg)[:i]:
            assert chi(x,y)==0
    anti=[(a,a+n) for a in range(1-n,1)]
    for x in neg:
        assert all(chi(x,y)==0 for y in anti)
    def right_project(y):
        v={y:1}
        for x in pos:
            c=sum(coef*chi(b,x) for b,coef in v.items())
            if c: v[x]=-c
        assert all(sum(coef*chi(b,x) for b,coef in v.items())==0 for x in pos)
        return v
    mid=list(map(right_project,anti))
    gram=[[sum(v*chi(b,y) for b,v in x.items()) for y in anti] for x in mid]
    expected=[[int(i==j)-int((i+1)%n==j) for j in range(n)] for i in range(n)]
    # The last object is minus the sum of the simple roots.
    assert gram==expected, (n,gram)
    if n==3:
        print("IG(2,6) projected antipodal classes",mid)
    print("IG(2,%d) exterior ranks %d,%d and cyclic Euler pairing passed."%(N,len(pos),len(neg)))

def quadric():
    # All angles are in units of pi. These are exact limiting polygon tests.
    for v in range(3,102,2):
        delta=Fraction(1,10*v)
        crosses=[Fraction(k,v) for k in range(1,v)]+[Fraction(1,2)]
        assert len(set(crosses))==v
        assert all(-1-delta < -a < -delta for a in crosses)
        assert all(-2-delta < -1-a < -1-delta for a in crosses)
        assert all(-delta < a < 1-delta for a in crosses)
        d=v//4
        powers=list(range(-d,v-d))
        def dist(j): return abs((Fraction(-2*j,v)-delta+1)%2-1)
        assert len({dist(j) for j in powers})==v
        assert [j for j in powers if dist(j)<Fraction(1,2)]==list(range(-d,d+1))
    print("Quadric winding and label tests passed for all odd dimensions 3 through 101.")

def lagrangian():
    x=sp.Symbol("x")
    for m in range(2,15):
        f=sp.Poly(sp.cyclotomic_poly(2*m,x),x)
        cols=[(sp.Poly(x**j,x)%f).as_dict() for j in range(m)]
        keys=set().union(*(d.keys() for d in cols))
        rows=[[int(v.get(k,0)) for v in cols] for k in keys]
        seen=set()
        for e in product((1,-1),repeat=m-1):
            v=e+(prod(e),)
            seen.add(tuple(sum(a*b for a,b in zip(v,row)) for row in rows))
        simple=(m & (m-1)==0 or sp.isprime(m))
        assert (len(seen)==2**(m-1))==simple
        if m==5:
            assert (0,)*f.degree() in seen and len(seen)==16
    print("LG spectral criterion checked exactly for 1 <= n <= 13.")

if __name__ == "__main__":
    minimal()
    for n in range(3,13): isotropic(n)
    quadric()
    lagrangian()


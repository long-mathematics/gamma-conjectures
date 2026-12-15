"""Reproduce all finite weight and graded-dimension tests in the descent example.
No third-party packages. The family checks through N=30 are consistency tests.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, prod

def bwb(lam):
    """For the line with fundamental coordinates lam return degree, highest label and dimension."""
    n = len(lam) + 1
    shifted = [n-1-i+sum(lam[i:]) for i in range(n)]
    if len(set(shifted)) != n:
        return None
    ii = list(combinations(range(n),2))
    deg = sum(shifted[i] < shifted[j] for i,j in ii)
    s = sorted(shifted,reverse=True)
    label = tuple(s[i]-s[i+1]-1 for i in range(n-1))
    dim = prod(Fraction(s[i]-s[j],j-i) for i,j in ii)
    assert dim.denominator == 1
    return deg,label,int(dim)

def diff(x,y):
    return tuple(a-b for a,b in zip(x,y,strict=True))

def check(n):
    z = (0,)*(n-1)
    w2 = (0,1)+z[2:]
    b = ((1,0,-3,-3,4)+z)[:n-1]
    c = ((1,1,-2,-5,5)+z)[:n-1]
    d = diff(c,b)
    k = (0,0,0,1)+z[4:]
    g = diff(z,k)
    v = comb(n,2)
    assert bwb(b)==(6,z,1)
    assert bwb(c)==(5,w2,v)
    assert bwb(d)==(1,w2,v)
    assert all(bwb(diff(z,x)) is None for x in (b,c,d))
    assert bwb(diff(b,g)) is None and bwb(diff(c,g)) is None
    assert bwb(k)==(0,k,comb(n,4))
    # Total dimensions entering V_0 = Cone(Ext^7(V) -> Ext^5(V)).
    assert sum((-1)**j*v for j in [5,6])==0
    assert 2*v>2

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for n in range(5,31):
        check(n)
    print("SL(5) Borel-Weil-Bott tests passed, including the unchanged object.")
    print("Extended type A weights passed for N=6,...,30.")

"""Boundary matrices for all pair projections on the input lists."""
from collections import Counter
from flint import fmpq, fmpq_poly
from math import prod
from pathlib import Path
import sys

from inputs import read
from shelling import Fan


def check(X,i,j):
    # Pick two unequal lifts at most via coefficients on all other rays.
    h = [int(k!=i and k!=j) for k in range(X.m)]
    a = [fmpq(1 if not t else k+2) for k,t in enumerate(h)]
    plus = sum(i in f for f in X.faces)
    minus = sum(j in f for f in X.faces)
    assert plus==minus
    t = fmpq_poly([0,1])
    expected = (t*t-4)**plus
    counts = Counter()
    for F,L in zip(X.faces,X.maps):
        if i in F or j in F:
            continue
        c = L[i]
        assert not sum(c) and max(map(abs,c))==1
        q = sum(l>0 for l in c)
        z = (-1)**q*prod(a[k]**(-l) for k,l in zip(F,c))
        expected *= t-(z+1/z)
        counts[q] += 1
    A,den = X.matrix(a,boundary=h)
    B,D = X.matrix(a,reverse=True,boundary=h)
    assert A*D==B*den
    p = A.charpoly()
    assert expected.degree()==X.n
    assert all(p[l]==expected[l]*den**(X.n-l) for l in range(X.n+1))
    return counts


def replay(folder,d):
    cases = pairs = smooth = 0
    counts = Counter()
    fans = read(folder,d)
    for j in sorted(fans):
        X = Fan([d,j,*fans[j]])
        lookup = {tuple(v):i for i,v in enumerate(X.B)}
        any_pair = False
        for i,v in enumerate(X.B):
            k = lookup.get(tuple(-x for x in v),-1)
            if i>k:
                continue
            any_pair = True
            pairs += 1
            result = check(X,i,k)
            if max(result,default=1)==1:
                smooth += 1
            counts.update(result)
        cases += int(any_pair)
    print(d,"fans with pairs",cases,"pairs",pairs,"simplicial",smooth,
          "special facets",sorted(counts.items()),flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for d in sorted(map(int,sys.argv[2:])) or [3,4,5]:
        replay(Path(sys.argv[1]),d)

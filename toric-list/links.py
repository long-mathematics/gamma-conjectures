"""Link prediction for the leading non-linear scales, using only ray relations."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

from collision import supports
from inputs import read
from shelling import Fan


def relation(X,R,f,L):
    """For a list of link labels, express its sum in the original facet basis."""
    G=X.faces[f]
    assert set(R) <= set(G)
    u=[sum(X.maps[f][j][r] for j in L) for r in range(X.d)]
    if any(x and a not in R for x,a in zip(u,G)):
        return None
    return [u[G.index(a)] for a in R]


def leading(X,i,R,fs):
    """Return a type even for a bounded splitting."""
    m=X.d+1-len(R)
    f=fs[0]
    C=[X.maps[f][i][X.faces[f].index(a)] for a in R]
    assert len(R)==4 and sorted(C)==[-1,-1,1,1]
    J=sorted({v for g in fs for v in X.faces[g]}-set(R))
    if m==1:
        assert not J
        return 'point'

    def sign(coeff):
        return -1 if sum(x for x,c in zip(coeff,C) if c<0)%2 else 1

    if len(J)==m:
        assert m in (2,3)
        K=relation(X,R,f,J)
        assert K is not None
        k=sum(K)
        assert k<m
        if k<=0:
            return 'long-segment' if m==2 else 'large-triangle'
        if m==2:
            return 'short-segment'
        if k==1:
            return 'triangle-two'
        if sign(K)==1:
            return 'triangle-one'
        assert sum(a*a*c for a,c in zip(K,C))==0
        assert sum(a**3 for a in K)==2
        return 'triangle-imaginary'

    assert m==3 and len(J)>=4
    short=[]
    for v,w in combinations(J,2):
        U=relation(X,R,f,[v,w])
        if U is None:
            continue
        assert sum(U)<2
        if sum(U)==1:
            short.append(sign(U))
    if not short:
        return 'wide-polygon'
    assert len(J)==4 and len(short)<=2
    if len(short)==1:
        return 'strip'
    return 'square-equal' if short[0]==short[1] else 'square-opposite'


def prediction(H):
    """Order of the fastest displacement and its multiplicity."""
    if H['triangle-one'] or H['triangle-imaginary']:
        return '1/2',4*(H['triangle-one']+H['triangle-imaginary'])
    count=3*(H['short-segment']+2*H['strip']+H['square-equal']+2*H['square-opposite'])
    if count:
        return '2/3',count
    if H['triangle-two']:
        return '4/5',5*H['triangle-two']
    return 'linear',0


def run(folder,d):
    fans=read(folder,d)
    for k in sorted(fans):
        X=Fan([d,k,*fans[k]])
        lookup={tuple(v):i for i,v in enumerate(X.B)}
        for i,b in enumerate(X.B):
            j=lookup.get(tuple(-a for a in b),-1)
            if j<i:
                continue
            E=supports(X,i,j)
            if E:
                types=sorted(leading(X,i,R,fs) for R,fs in E.items())
                print(d,k,i,j,*prediction(Counter(types)),*types)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    for d in list(map(int,sys.argv[2:])) or (4,5,6):
        run(Path(sys.argv[1]),d)

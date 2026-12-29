"""Identify the 34 remaining sixfold sheaves by a rational and ball computation."""
from itertools import combinations
import json
from math import factorial
from pathlib import Path
import sys

from flint import fmpq_mat
from boundary import read_cases, reduce_rays, restore, star
from dual import solve
from gauge import Quantum
from shelling import Fan
from spectrum import classify


def subsets(S):
    for n in range(1,len(S)+1):
        yield from combinations(S,n)


def negative(X,S,I,adjoint):
    """Prove no sections by a nonnegative relation on the link."""
    ids,N,J=star(X,S)
    found=False
    for t in ids:
        F,L=X.faces[t],X.maps[t]
        for j in J:
            if j in F:
                continue
            row=L[j]
            h=sum(row[F.index(a)] for a in I)
            u=[row[F.index(a)] for a in F if a not in S]
            if adjoint:
                assert 1-sum(u)-h>0
            if h>0 and max(u)<=0:
                found=True
    assert found,(X.key,S,I)


def geometry(X,S,kind):
    """Find minus the half normal determinant on the support."""
    ids,N,J=star(X,S)
    if kind=='union':
        assert len(S)==2
        N=[j for j in N if all(X.first((j,k))<0 for k in S)]
        for I in subsets(S):
            negative(X,I,I,False)
    else:
        assert kind=='face'
        for I in subsets(S):
            negative(X,S,I,True)
    F,L=X.faces[ids[0]],X.maps[ids[0]]
    u=[sum(row[F.index(i)] for i in S) if j not in F and j not in N else 0
       for j,row in enumerate(L)]
    assert all(v%2==0 for v in u)
    return [v//2 for v in u]


def expected(q,S,kind):
    """Use the Koszul resolution, with a single equation for a union."""
    divs=[q.div[i] for i in S]
    if kind=='union':
        divs=[divs[0]+divs[1]]
    v=fmpq_mat(q.n,1)
    v[0,0]=1
    for D in divs:
        p=fmpq_mat(q.n,1)
        r=D*v
        for k in range(1,q.d+1,2):
            p+=r/factorial(k)/2**(k-1)
            r=D*(D*r)
        v=p
    return [x*factorial(h) for x,h in zip(v.entries(),q.deg)]


def replay(entry,raw=None):
    key,kind,S,prec,order,record=entry
    if raw is not None:
        assert reduce_rays(Fan([6,key,*raw[key]]))==record
    X=restore(6,key,record)
    tag=classify(X)
    assert tag in ('O-','R-')
    h=geometry(X,S,kind)
    q=Quantum(X).gauge()
    w=solve(q,prec,order)
    val=expected(q,S,kind)
    assert any(val)
    assert w==val or w==[-x for x in val]
    print(key,tag,"rank",X.n,kind,*S,"half",*h,"isolated",X.n,flush=True)


def cases():
    return json.loads(Path(__file__).with_name('dual6.json').read_text())


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    from inputs import read
    read_cases(6)
    raw=read(Path(sys.argv[1]),6) if len(sys.argv)>1 else None
    for entry in cases():
        replay(entry,raw)
    print('all dual checks in dimension 6')

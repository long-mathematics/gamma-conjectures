"""Check data for the analytic walls with imaginary leading displacement."""
import argparse
from pathlib import Path

from flint import ctx

from collision import classify, minimum, supports
from inputs import read
from links import leading, relation
from shelling import Fan


def inspect(X,i,j,R,F):
    f=F[0]
    c=[X.maps[f][i][X.faces[f].index(a)] for a in R]
    J=sorted({v for g in F for v in X.faces[g]}-set(R))
    assert len(J)==3
    P=relation(X,R,f,J)

    def sign(u):
        return -1 if sum(a for a,b in zip(u,c) if b<0)%2 else 1

    constant=0
    for v in range(X.m):
        if v in R or v in J or v in (i,j):
            continue
        h=relation(X,R,f,[v])
        if h is not None:
            assert sum(h)<=0
            if sum(h)==0:
                constant+=sign(h)
    assert constant==0
    label=leading(X,i,R,F)
    if label=='triangle-imaginary':
        assert (sum(P),sign(P))==(2,-1)
        assert sum(a*a*b for a,b in zip(P,c))==0 and sum(a**3 for a in P)==2
        return ','.join(('+' if b>0 else '-')+str(v) for v,b in zip(R,c))
    assert label=='large-triangle' and sum(P)<=0
    return None


def replay(folder,geometry,exe):
    fans=read(folder,6)
    selected=[]
    for line in geometry.read_text().splitlines():
        d,k,i,j,_,count,*rest=line.split()
        if 'triangle-imaginary' in rest:
            assert d=='6'
            selected.append(tuple(map(int,(k,i,j,count))))
    assert len(selected)==len(set(selected))==32
    for k,i,j,n in sorted(selected):
        X=Fan([6,k,*fans[k]])
        assert i<j and all(a+b==0 for a,b in zip(X.B[i],X.B[j]))
        E=supports(X,i,j)
        terms=[inspect(X,i,j,R,F) for R,F in E.items()]
        linear=sorted(t for t in terms if t)
        assert n==4*len(linear) and n>0
        assert classify(X,i,j,E,exe)==('Gamma-imaginary',n)
        lo,hi=minimum(X,i,j)
        a=int((lo*10**6).floor().unique_fmpz())
        assert lo>3 and hi*10**6<a+1
        print(k,i,j,'floor',a,'forms',*linear,flush=True)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ctx.prec=120
    parser=argparse.ArgumentParser()
    parser.add_argument('folder',type=Path)
    parser.add_argument('--geometry',type=Path,default=Path(__file__).with_name('strips-links.log'))
    parser.add_argument('--exe',type=Path)
    args=parser.parse_args()
    replay(args.folder,args.geometry,args.exe)

"""Find the first change of the fan of each polar face under adjunction."""
import argparse
from collections import Counter
from fractions import Fraction
from pathlib import Path

from collision import supports
from inputs import read
from sevenfold import source, COUNT
from shelling import Fan


def level(X,R,fs):
    if len(R)==X.d:
        return Fraction()
    J=sorted({j for f in fs for j in X.faces[f]}-set(R))
    assert J
    displacement=None
    for f in fs:
        F=X.faces[f]
        assert set(R)<=set(F)
        for j in J:
            if j in F:
                continue
            row=X.maps[f][j]
            slack=X.slack[f][j]
            loss=1-sum(x for i,x in zip(F,row) if i not in R)
            assert slack==1-sum(row)>0
            if loss>0:
                t=Fraction(slack,loss)
                displacement=t if displacement is None else min(t,displacement)
    assert displacement and displacement>0
    return max(Fraction(0),1-displacement)


def rows(X):
    lookup={tuple(v):i for i,v in enumerate(X.B)}
    for i,b in enumerate(X.B):
        j=lookup.get(tuple(-x for x in b),-1)
        if j<i:
            continue
        E=supports(X,i,j)
        if E:
            heights=sorted(level(X,R,fs) for R,fs in E.items())
            b=max(heights)
            alpha=2*(1-b)/(2-b)
            yield X.d,X.key,i,j,alpha,heights


def check(folder,d,start,stop):
    if d==7:
        at=source(folder/'smooth_fano_7d.gz')
        ids=range(COUNT)
    else:
        fans=read(folder,d)
        at=lambda k:Fan([d,k,*fans[k]])
        ids=sorted(fans)
    for k in ids:
        if start<=k<stop:
            for d,key,i,j,order,values in rows(at(k)):
                print(d,key,i,j,order,*values,flush=True)


def report(paths,compare):
    seen=set()
    counts=Counter()
    full=Counter()
    cert={}
    if compare:
        for line in compare.read_text().splitlines():
            d,j,a,b,label,*_=line.split()
            assert (d,j,a,b) not in cert
            cert[d,j,a,b]='1' if label=='linear' else label
    for p in paths:
        for row in p.read_text().splitlines():
            d,j,a,b,alpha,*values=row.split()
            tag=d,j,a,b
            assert tag not in seen
            seen.add(tag)
            if compare:
                assert cert[tag]==alpha
            v=list(map(Fraction,values))
            t=max(v)
            assert v==sorted(v) and min(v)>=0 and t<1
            assert Fraction(alpha)==2*(1-t)/(2-t)
            counts[int(d),Fraction(alpha)]+=1
            full.update((int(d),u) for u in v)
    if compare:
        assert set(cert)==seen
    for (d,h),n in sorted(full.items()):
        print('dimension',d,'beta',h,'supports',n)
    for (d,h),n in sorted(counts.items()):
        print('dimension',d,'exponent',h,'pairs',n)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('dimensions',type=int,nargs='*')
    ap.add_argument('--range',nargs=2,type=int,default=(0,COUNT))
    ap.add_argument('--report',nargs='+',type=Path)
    ap.add_argument('--compare',type=Path)
    args=ap.parse_args()
    if args.report:
        report(args.report,args.compare)
    else:
        assert args.dimensions and not args.compare
        for d in args.dimensions:
            assert d in range(4,8)
            check(args.folder,d,*args.range)

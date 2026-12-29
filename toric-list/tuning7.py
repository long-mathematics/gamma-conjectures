"""Apply the uniform obstruction and isolate the imaginary cases in dimension seven."""
import argparse
from collections import Counter
from fractions import Fraction
from pathlib import Path

from flint import fmpz_mat
from nef_value import source, level, supports, COUNT

THIRD=Fraction(2,3)


def sign(X,i,R,fs):
    # Labels tight on the whole first adjoint polytope.
    J={j for f in fs for j in X.faces[f]}-set(R)
    for f in fs:
        J={j for j in J if sum((3 if v in R else 2)*x
                                for v,x in zip(X.faces[f],X.maps[f][j]))==2}
    assert len(J)==3
    f=fs[0]
    F=X.faces[f]
    V=fmpz_mat([[t for u,t in zip(F,X.maps[f][j]) if u not in R]
                for j in sorted(J)])
    assert V.rank()==2 and all(sum(col)==0 for col in V.transpose().tolist())
    K=[sum(X.maps[f][j][s] for j in J) for s in range(X.d)]
    assert sum(K)==2 and all(k==0 or v in R for v,k in zip(F,K))
    return (-1)**(sum(t for t,c in zip(K,X.maps[f][i]) if c<0)%2)


def table(folder,levels,targets):
    at=source(folder/'smooth_fano_7d.gz')
    tally=Counter()
    cuts=Counter()
    seen=set()
    prev=-1
    for row in levels.read_text().splitlines():
        d,k,i,j,alpha,*values=row.split()
        k,i,j=map(int,(k,i,j))
        assert d=='7' and prev<=k<COUNT and i<j and (k,i,j) not in seen
        seen.add((k,i,j))
        vals=list(map(Fraction,values))
        b=max(vals)
        assert min(vals)>=0 and b<1 and Fraction(alpha)==2*(1-b)/(2-b)
        if len(vals)>1:
            tally['multiple']+=1
        if sum(v>0 for v in vals)>1:
            tally['multiple fast']+=1
        if THIRD in vals:
            if prev!=k:
                X=at(k)
                prev=k
            assert tuple(-a for a in X.B[i])==tuple(X.B[j])
            cases=[(level(X,R,fs),R,fs) for R,fs in supports(X,i,j).items()]
            assert sorted(v for v,_,_ in cases)==vals
            signs=[sign(X,i,R,fs) for v,R,fs in cases if v==THIRD]
            for s in signs:
                tally['triangle sign '+str(s)]+=1
        else:
            signs=[]
        if not b:
            tag='linear'
        elif any(v and v!=THIRD for v in vals):
            tag='obstructed by exponent'
        elif 1 in signs:
            tag='obstructed by sign'
        else:
            assert set(signs)=={-1}
            tag='imaginary'
        cuts[tag]+=1
        if targets and tag in ('imaginary','linear'):
            print(k,i,j,tag,len(signs),file=targets)
    print('pairs',len(seen))
    for C in (tally,cuts):
        for tag,n in sorted(C.items()):
            print(tag,n)
    print('uniform obstruction',cuts['obstructed by exponent']+cuts['obstructed by sign'])


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('levels',type=Path)
    ap.add_argument('--targets',type=argparse.FileType('w'))
    args=ap.parse_args()
    table(args.folder,args.levels,args.targets)

"""The sevenfold rows reached by a nef deformation to an orbit closure."""
import argparse
import json
from pathlib import Path

from flint import ctx, fmpq, fmpz_poly
from boundary import entropy, geometry, majorant, separate
from segment import segment
from sevenfold import source, read_witnesses
from spectrum import check


def replay(X,entry,wanted,exe):
    j,S,V,a,b,u,v=entry
    assert j==X.key and wanted in ("O-","R-") and min(u,v)>0
    assert all(isinstance(x,int) for x in V)
    half=geometry(X,S,V)
    coeff=segment(X,V,exe)
    P=fmpz_poly([f(1) for f in coeff])
    Q=fmpz_poly([f(0) for f in coeff])
    code,_,_,_,leader=check(X,P,details=True)
    a1=a[1] if isinstance(a,list) else a
    assert code==wanted and leader*b>a1
    roots=P.complex_roots()
    assert sum(m for z,m in roots if z.real*b>a1)==1
    assert all(z.real*b>a1 or z.real*b<a1 for z,m in roots)
    separate(coeff,a,b)
    assert any(z.real*v>u for z,m in Q.complex_roots())
    cells,safe,depth=entropy(X,S,V,fmpq(u,v))
    if majorant.cache_info().currsize>180000:
        majorant.cache_clear()
    print(j,code,"rank",X.n,"face",*S,"half",*half,
          "cells",cells,"interior",safe,"depth",depth,flush=True)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions.")
    here=Path(__file__).parent
    parser=argparse.ArgumentParser()
    parser.add_argument("input",type=Path)
    parser.add_argument("--data",type=Path,default=here/"wall7.json")
    parser.add_argument("--exe",type=Path)
    parser.add_argument("--part",nargs=2,type=int,default=[0,1])
    args=parser.parse_args()
    at=source(args.input)
    alt=read_witnesses(here/"sevenfold.csv")
    data=json.loads(args.data.read_text())
    i,count=args.part
    assert 0<=i<count and len(set(row[0] for row in data))==len(data)
    ctx.prec=100
    for row in data:
        j=row[0]
        if j%count==i:
            replay(at(j),row,alt[j][2],args.exe)

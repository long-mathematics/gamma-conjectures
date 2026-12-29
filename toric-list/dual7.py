"""Recover the outstanding sevenfold indices from the dual equation and check the sheaves."""
import argparse
import json
from pathlib import Path

from flint import ctx
from gauge import Quantum
from resolvent import solve
from sevenfold import source, read_witnesses, test
from support import geometry, character


def replay(X,row,tag):
    j,groups,prec,order,end_order,mode=row
    assert X.key==j and tag in ("O-","R-") and mode in ("direct","balanced")
    assert test(X)==tag
    half=geometry(X,groups)
    q=Quantum(X).gauge()
    w,steps=solve(q,prec,order,end_order,mode=="balanced")
    z=character(q,groups)
    assert w==z or w==[-x for x in z]
    support=" ".join("+".join(map(str,S)) for S in groups)
    print(j,tag,"rank",X.n,"equations",support,"half",*half,
          "steps",steps,"isolated",X.n,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    here=Path(__file__).parent
    parser=argparse.ArgumentParser()
    parser.add_argument("input",type=Path)
    parser.add_argument("--data",type=Path,default=here/"dual7.json")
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
            replay(at(j),row,alt[j][2])

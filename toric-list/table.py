"""Replay a classified dimension against the original list and short witnesses."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys

from inputs import read, SIZES
from shelling import Fan
from spectrum import classify


def different(A,B):
    # An equivalence must send the first facet to a facet in the second fan.
    goal = set(A.maps[0])
    pattern = sorted(A.slack[0])
    columns = sorted(tuple(sorted(c)) for c in zip(*goal))
    for i,row in enumerate(B.slack):
        if pattern!=sorted(row):
            continue
        if sorted(tuple(sorted(c)) for c in zip(*B.maps[i]))!=columns:
            continue
        for pi in permutations(range(A.d)):
            if all(tuple(v[j] for j in pi) in goal for v in B.maps[i]):
                return False
    return True


def witness_list(path):
    with path.open() as f:
        rows = csv.reader(f)
        assert next(rows)==["dimension","number","rank","index","all_ones","log2_weights"]
        data={}
        for d,j,n,r,code,w in rows:
            t = int(d),int(j)
            assert t not in data and 0<=t[1]<SIZES[t[0]] and code!="O+"
            data[t] = int(n),int(r),code,[2**int(h,36) for h in w]
    return data


def run(folder,d):
    raw=read(folder,d)
    assert set(raw)==set(range(SIZES[d]))
    tested=Counter()
    seen=defaultdict(list)
    alt=witness_list(Path(__file__).with_name("witnesses.csv"))
    collisions=0
    checked=0
    for j in sorted(raw):
        X=Fan([d,j,*raw[j]])
        key=sha256(repr(X.signature).encode()).digest()
        for i in seen[key]:
            assert different(X,Fan([d,i,*raw[i]])), (i,j)
            collisions+=1
        seen[key].append(j)
        code=classify(X,cross=True)
        tested[code]+=1
        if (d,j) in alt:
            n,r,expected,W=alt[d,j]
            assert (X.n,X.index,code)==(n,r,expected)
            assert classify(X,W,cross=True)=="O+", (d,j,W)
            checked+=1
        else:
            assert code=="O+", (d,j,code)
    assert checked==sum(1 for k in alt if k[0]==d)
    print(d,len(raw),"all ones",*(f"{t}={tested[t]}" for t in
          ("O+","O-","R+","R-","C+","C-")),"changed",checked,
          "extra equivalence tests",collisions,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    folder=Path(sys.argv[1])
    for d in sorted(map(int,sys.argv[2:])) or SIZES:
        run(folder,d)

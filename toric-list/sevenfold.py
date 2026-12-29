"""Exact replay of disjoint index ranges, followed by a global distinctness test."""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
from hashlib import sha256
from itertools import combinations
from pathlib import Path

from flint import arb_poly, arb, ctx, fmpz_mat, fmpz_poly
from shelling import Fan
from spectrum import check, saddle
from table import different


COUNT = 72256
DIGEST = "8160608b21453952f805921e98ac8572550d5d71e0c36c0ff7233e7c4c6924d0"
CODES = ("O+", "O-", "R+", "R-", "C+", "C-")


def dual(B):
    """Discover candidate facets by walking across ridges. Fan rechecks closure."""
    rows = fmpz_mat(B)
    d = rows.ncols()
    for tail in combinations(range(1,len(B)),d-1):
        s = (0,)+tail
        A = fmpz_mat([B[i] for i in s])
        if abs(A.det())!=1:
            continue
        V = A.inv(integer=True)
        if (A*V)[0,0]<0:
            V = -V
        if max(map(sum,(rows*V).tolist()))<=1:
            break
    else:
        raise ValueError("no initial facet")
    todo = [s]
    seen = {s}
    result = []
    while todo:
        s = todo.pop()
        A = fmpz_mat([B[i] for i in s])
        V = A.inv(integer=True)
        if (A*V)[0,0]<0:
            V = -V
        result.append([-int(sum(row)) for row in V.tolist()])
        L = (rows*V).tolist()
        slack = [1-int(sum(row)) for row in L]
        for k,i in enumerate(s):
            r = min((j for j,row in enumerate(L) if row[k]==-1),key=slack.__getitem__)
            nxt = tuple(sorted(s[:k]+(r,)+s[k+1:]))
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return result


def source(path):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest()==DIGEST
    rows = gzip.decompress(raw).decode().split("FACETS")[1:]
    assert len(rows)==COUNT

    def at(j):
        B = [list(map(int,a.split())) for a in rows[j].strip().splitlines()]
        assert B and all(len(b)==8 and b[0]==1 for b in B)
        B = [b[1:] for b in B]
        return Fan([7,j,B,dual(B)])
    at.picard = tuple(len(row.strip().splitlines())-7 for row in rows)
    return at


def single_exterior(Q,R):
    """Sufficient Pellet test with root squaring. On failure use full isolation."""
    A = arb_poly([arb(c) for c in Q.coeffs()])(arb_poly([0,R]))
    n = Q.degree()
    v = arb_poly([0,1])
    for step in range(14):
        c = A.coeffs()
        if len(c)!=n+1 or not all(x.is_finite() for x in c):
            return False
        if step>2 and abs(c[n-1])>sum(map(abs,c[:n-1]))+abs(c[n]):
            return True
        M = max(x.abs_upper() for x in c)
        if not M.is_finite() or not M>0:
            return False
        A = (arb_poly(c[::2])*(1/M))**2-v*(arb_poly(c[1::2])*(1/M))**2
    return False


def test(X,W=None):
    p,den = X.polynomial(W,cross=True)
    if W is None:
        W = [1]*X.m
    r = X.index
    Q = fmpz_poly(p.coeffs()[X.n%r::r])
    assert Q.degree()==X.n//r and den>=1
    ctx.prec = max(180,X.n*2)
    S,_ = saddle(X,W)
    if S>0 and single_exterior(Q,(S*den*255/256)**r):
        return "O+"
    return check(X,p,den,W)


def read_witnesses(path):
    data = {}
    with path.open() as f:
        rows = csv.reader(f)
        assert next(rows)==["number","rank","index","all_ones","log2_weights"]
        for j,n,r,code,w in rows:
            j = int(j)
            assert 0<=j<COUNT and j not in data and code in CODES[1:]
            assert w.isalnum() and w.isascii()
            data[j] = int(n),int(r),code,w
    return data


def replay(at,alt,start,end):
    assert 0<=start<end<=COUNT
    for j in range(start,end):
        X = at(j)
        code = test(X)
        if j in alt:
            n,r,wanted,w = alt[j]
            assert (X.n,X.index,code)==(n,r,wanted) and len(w)==X.m, j
            assert test(X,[2**int(a,36) for a in w])=="O+", j
        else:
            assert code=="O+", j
            w = "-"
        key = sha256(repr(X.signature).encode()).hexdigest()
        print(j,X.n,X.index,code,w,key,flush=True)


def summarize(at,alt,paths):
    seen = defaultdict(list)
    stats = Counter()
    by_picard = defaultdict(Counter)
    by_index = defaultdict(Counter)
    tested = set()
    pairs = 0
    for path in paths:
        with path.open() as f:
            for line in f:
                j,n,r,code,w,key = line.split()
                j = int(j)
                assert 0<=j<COUNT and j not in tested and len(key)==64
                assert alt.get(j,(int(n),int(r),"O+","-"))==(int(n),int(r),code,w)
                tested.add(j)
                stats[code] += 1
                by_picard[at.picard[j]][code] += 1
                by_index[int(r)][code] += 1
                if w!="-":
                    assert max(int(x,36) for x in w)<=10 and len(w)==7+at.picard[j]
                for k in seen[key]:
                    A,B = at(j),at(k)
                    assert different(A,B), (j,k)
                    pairs += 1
                seen[key].append(j)
    assert len(tested)==COUNT
    print(7,COUNT,"all ones",*(f"{c}={stats[c]}" for c in CODES),
          "changed",len(alt),"extra equivalence tests",pairs)

    for title,table in (("Picard",by_picard),("index",by_index)):
        print(title,*CODES,"total")
        for j,C in sorted(table.items()):
            print(j,*(C[k] for k in CODES),sum(C.values()))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    parser = argparse.ArgumentParser()
    parser.add_argument("input",type=Path)
    parser.add_argument("--witnesses",type=Path,
                        default=Path(__file__).with_name("sevenfold.csv"))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--range",nargs=2,type=int,default=[0,COUNT])
    mode.add_argument("--summarize",nargs="+",type=Path)
    args = parser.parse_args()
    at = source(args.input)
    alt = read_witnesses(args.witnesses)
    if args.summarize:
        summarize(at,alt,args.summarize)
    else:
        replay(at,alt,*args.range)

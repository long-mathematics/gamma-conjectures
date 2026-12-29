"""Replay toric construction trees. No candidate generation, rounding or LP calls."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import argparse
import gzip
import json
from pathlib import Path
import sys

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "toric-list"))
from inputs import read, SIZES
from shelling import Fan
from table import different


def inverse(rows):
    a = fmpz_mat(rows)
    assert abs(a.det()) == 1
    b = a.inv(integer=True)
    if (a*b)[0, 0] == -1:
        b = -b
    assert (a*b).is_one()
    return b


def regular(B, F):
    n = len(B)
    if not n:
        assert F == {frozenset()}
        return
    d = len(B[0])
    assert len(set(B)) == n and all(len(b) == d and any(b) for b in B)
    assert frozenset().union(*F) == frozenset(range(n))
    edges = Counter()
    for f in F:
        assert len(f) == d
        assert abs(fmpz_mat([B[i] for i in f]).det()) == 1
        edges.update(f-{i} for i in f)
    assert set(edges.values()) == {2}


def project(B, basis, link):
    """Fan of the orbit closure, with rays relabelled in increasing order."""
    rest = sorted(frozenset().union(*link))
    face = list(basis) + sorted(next(iter(link)))
    T = inverse([B[i] for i in face])
    if not rest:
        return (), {frozenset()}
    R = fmpz_mat([B[i] for i in rest]) * T
    rays = tuple(tuple(map(int, row[len(basis):])) for row in R.tolist())
    rename = {u: i for i, u in enumerate(rest)}
    return rays, {frozenset(rename[j] for j in f) for f in link}


def wall(B, F, E, S, height):
    assert len(height) == len(B) and all(type(z) is int for z in height)
    assert sum(height[i] for i in E) == sum(height[i] for i in S)
    rays = fmpz_mat(B)
    for f in F:
        order = sorted(f)
        h = fmpz_mat([[height[i]] for i in order])
        values = rays * inverse([B[i] for i in order]) * h
        flat = f | S if E <= f else f
        for j, top in enumerate(height):
            gap = top - int(values[j, 0])
            assert gap >= 0 and (gap == 0) == (j in flat)


def indices(raw, n):
    assert isinstance(raw, list)
    assert all(type(i) is int and 0 <= i < n for i in raw)
    assert sorted(set(raw)) == raw
    return frozenset(raw)


def replay(B, F, node, counts):
    regular(B, F)
    if not B:
        assert node == []
        return 0, 0
    step, nxt, *center = node
    assert len(step) in (2, 3)
    n = len(B)
    S = indices(step[1], n)
    if len(step) == 3:
        E = indices(step[0], n)
        assert 2 <= len(E) < len(S)
    else:
        e = step[0]
        assert type(e) is int and -1 <= e < n
        E = frozenset() if e < 0 else frozenset([e])
    assert not E & S and len(S) >= 2
    for col in zip(*B):
        assert sum(col[j] for j in S) == sum(col[j] for j in E)
    assert not any(S <= f for f in F)
    star = {f for f in F if E <= f}
    link = {f-(E | S) for f in star}
    assert link and star == {(E | S | g)-{i} for i in S for g in link}
    if not E:
        assert not center
        counts["bundle"] += 1
        U = project(B, sorted(S)[:-1], link)
        assert len(U[0]) == n-len(S)
        a, b = replay(*U, nxt, counts)
        return a, b+1
    cnode, = center
    center_fan = project(B, sorted(E) + sorted(S)[:-1], link)
    a, b = replay(*center_fan, cnode, counts)
    new = {(S | E | g)-{i} for i in E for g in link}
    assert len(new) == len(E)*len(link) and not new & F
    G = (F-star) | new
    assert len(G) == len(F) - (len(S)-len(E))*len(link)
    flip = int(len(E) > 1)
    if flip:
        wall(B, F, E, S, step[2])
        counts["flip"] += 1
        counts[(len(S), len(E), len(B[0])-len(S)-len(E)+1)] += 1
        T = B
    else:
        counts["blowup"] += 1
        e, = E
        assert all(e not in f for f in G)
        T = B[:e]+B[e+1:]
        G = {frozenset(i-int(i > e) for i in f) for f in G}
    u, v = replay(T, G, nxt, counts)
    return flip+a+u, 1+max(b, v)


def dataset(folder, d):
    if d < 7:
        raw = read(folder, d)
        assert set(raw) == set(range(SIZES[d]))
        for k in sorted(raw):
            yield k, *raw[k]
    else:
        from sevenfold import COUNT, DIGEST, dual
        buf = (folder/"smooth_fano_7d.gz").read_bytes()
        assert sha256(buf).hexdigest() == DIGEST
        chunks = gzip.decompress(buf).decode().split("FACETS")[1:]
        assert len(chunks) == COUNT
        for k, block in enumerate(chunks):
            B = [list(map(int, line.split()))[1:] for line in block.strip().splitlines()]
            yield k, B, dual(B)


def verify(folder, d):
    counts = Counter()
    seen = defaultdict(list)
    flips = Counter()
    depth = pairs = total = 0
    with (HERE / f"trees{d}.jsonl").open() as inp:
        for k, B, P in dataset(folder, d):
            Y = Fan([d, k, B, P])
            key = sha256(repr(Y.signature).encode()).digest()
            for j, B1, P1 in seen[key]:
                assert different(Y, Fan([d, j, B1, P1]))
                pairs += 1
            seen[key].append((k, B, P))
            label, tree = json.loads(next(inp))
            assert label == k
            a, b = replay(tuple(map(tuple, B)), set(map(frozenset, Y.faces)), tree, counts)
            flips[a] += 1
            depth = max(depth, b)
            total += 1
        assert not inp.read()
    print("dimension", d, "verified", total, "signature pairs", pairs, "max depth", depth)
    print("trees by number of flips", sorted(flips.items()))
    print("steps", sorted((k, v) for k, v in counts.items() if isinstance(k, str)))
    print("flip types (r,s,dim center)", sorted((k, v) for k, v in counts.items()
                                             if isinstance(k, tuple)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("dims", type=int, choices=range(3, 8), nargs="+")
    args = parser.parse_args()
    for d in args.dims:
        verify(args.folder, d)

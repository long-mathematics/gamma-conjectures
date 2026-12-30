"""A second proof by recursion on cones of each original fan only."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import argparse
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "toric-list"))
from inputs import read, SIZES
from shelling import Fan
from table import different
from sevenfold import source, COUNT
from fans import replay


def recurse(X):
    # X.maps[f][v] is the integral coordinate row in the ordered basis X.faces[f].
    def plan(U, stars, j):
        terminal = None
        centers = {}
        for f in stars:
            if j in X.faces[f]:
                continue
            row = [(v, c) for v, c in zip(X.faces[f], X.maps[f][j]) if v not in U]
            if any(abs(c) > 1 for v, c in row) or sum(c for v, c in row) > 0:
                return None
            E = frozenset(v for v, c in row if c == 1)
            M = frozenset(v for v, c in row if c == -1)
            assert len(M) >= len(E) and M
            if E:
                centers[E, M] = U | E | M
            else:
                assert terminal is None or terminal == U | M
                terminal = U | M
        assert terminal is not None
        return terminal, centers

    @lru_cache(None)
    def visit(U):
        # A higher-dimensional cone U represents a smaller orbit closure.
        stars = [k for k, f in enumerate(X.faces) if U.issubset(f)]
        assert stars
        if len(U) == X.d:
            return 0, 0, 0
        rays = frozenset().union(*(X.faces[f] for f in stars)) - U
        assert len(rays) > X.d-len(U)
        for j in sorted(rays):
            move = plan(U, stars, j)
            if move is None:
                continue
            terminal, centers = move
            a = visit(terminal)
            if a is None:
                continue
            flips, blows, bundles = a
            for (E, M), child in centers.items():
                b = visit(child)
                if b is None:
                    break
                flips += b[0] + int(len(E) >= 2)
                blows += b[1] + int(len(E) == 1)
                bundles += b[2]
            else:
                return flips, blows, bundles+1
        return None

    return visit(frozenset())


def fallback(X, tree):
    # This root has no legal ray even before the recursion.
    for j in range(X.m):
        assert any(max(map(abs, M[j])) >= 2 for M in X.maps)
    counts = Counter()
    replay(tuple(map(tuple, X.B)), set(map(frozenset, X.faces)), tree, counts)
    assert counts["flip"] == 0
    return counts["flip"], counts["blowup"], counts["bundle"]


def verify(folder, d, start, stop):
    alternatives = {}
    if d == 7:
        at = source(folder / "smooth_fano_7d.gz")
        size = COUNT
        rows = (HERE / 'exceptions7.jsonl').read_text().splitlines()
        alternatives = dict(map(json.loads, rows))
        assert len(rows) == len(alternatives) == 2
    else:
        assert d in SIZES
        raw = read(folder, d)
        size = SIZES[d]
        assert set(raw) == set(range(size))
        def at(k):
            return Fan([d, k, *raw[k]])
    stop = size if stop is None else stop
    assert 0 <= start < stop <= size
    histogram = Counter()
    total = [0, 0, 0]
    groups = defaultdict(list)
    pairs = 0
    for k in range(start, stop):
        X = at(k)
        key = sha256(repr(X.signature).encode()).digest()
        for j in groups[key]:
            assert different(X, at(j)), (k, j)
            pairs += 1
        groups[key].append(k)
        answer = recurse(X)
        assert (answer is None) == (k in alternatives), (d, k)
        if answer is None:
            answer = fallback(X, alternatives[k])
            print("tree for", k, *answer)
        for i, value in enumerate(answer):
            total[i] += value
        histogram[answer[0]] += 1
    print("dimension", d, "half-open range", start, stop, "pairs", pairs)
    print("flips, blowups, bundles", *total)
    print("histogram by flips", sorted(histogram.items()), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("dims", type=int, choices=range(3, 8), nargs="+")
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--stop", type=int)
    opts = parser.parse_args()
    for d in opts.dims:
        verify(opts.folder, d, opts.start, opts.stop)

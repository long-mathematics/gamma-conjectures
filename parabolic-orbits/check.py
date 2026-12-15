"""Exact tests of two-plane layers and the zero Hecke calculation."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'marked-paths'/'checks'))
from flag import desc, first, full_labels, inverse, right, weyl


def cost(pair):
    return sum(map(abs, pair))


def checks(n):
    N = 2*n
    pairs = [(s, t) for s in range(1-n, n) for t in range(s, n)]
    def rotate(z):
        a, b = z
        if a == 1-n:
            return b, n-1
        return a-1, b-1

    def sep(z):
        d = z[1]-z[0]+1
        return min(d, N-d)

    retained = []
    for d in range(1, n+1):
        C = {z for z in pairs if sep(z) == d}
        start = min(C)
        arc = [start]
        while rotate(arc[-1]) != start:
            arc.append(rotate(arc[-1]))
        assert C == set(arc) and len(C) == (N if d < n else n)
        for cut in set(map(cost, arc)):
            assert sum(cost(z) <= cut < cost(rotate(z)) for z in C) <= 1
        delete = max(C, key=lambda z: (cost(z), z[0]))
        retained.extend(C-{delete})

    # Enumerate the inverse-word descent costs without constructing the full group.
    def key(a):
        return a < 0, a
    hist = Counter()
    for i, j in combinations(range(1, n+1), 2):
        for s, t in product([1, -1], repeat=2):
            a, b = sorted((s*i, t*j), key=key)
            w = (a, b)+tuple(k for k in range(1, n+1) if k not in (i, j))
            hist[sum(r*h for r, h in enumerate(desc(inverse(w)), 1))] += 1
    assert hist == Counter(map(cost, retained))
    assert sum(map(cost, retained)) == n*(n-1)*(4*n-3)//2

    # Three reciprocal polynomials. The last has no dimension interpretation.
    for case in ['cyclic', 'dimension', 'sample']:
        principal = case == 'cyclic'

        @cache
        def c(a):
            if principal:
                return int(a in (0, N))
            if case == 'sample':
                d = min(a, N-a)
                return 1 if not d else (d*d+5*d+3) % 13-6
            return (-1)**a*comb(N, a)

        @cache
        def h(j):
            if j < 0:
                assert j >= -N
                return -int(j == -N)
            if not j:
                return 1
            return -sum(c(a)*h(j-a) for a in range(1, min(N, j)+1))

        @cache
        def pairing(x, y):
            a, b = x
            s, t = y
            def det(k):
                return h(s-a-k)*h(t-b-k)-h(t+1-a-k)*h(s-b-1-k)
            return det(0)-det(1)

        if principal:
            for x, y in product(pairs, repeat=2):
                assert pairing(x, y) == int(x == y)-int(x == rotate(y))
        elif case == 'dimension' and n <= 6:
            # Independently sum the two homogeneous characters with the
            # symplectic Weyl dimension formula on the complete flag.
            for (a, b), (s, t) in product(pairs, repeat=2):
                z = sum(weyl((j-i, s+t-j-a-b+i)+(0,)*(n-2))
                        for i in range(a, b+1) for j in range(s, t+1))
                assert z == pairing((a, b), (s, t))
            weyl.cache_clear()

        for m in range(2*n-1):
            small = [z for z in pairs if cost(z) < m]
            p, q = max(0, m-n+1), min(m, n-1)
            mixed = [(-i, m-i) for i in range(p, q+1)]
            edge = [(p, q)] if m >= n else []
            columns = edge+mixed
            negative = [z for z in pairs if cost(z) == m and -q < z[0] <= z[1] < 0]
            positive = [(-b, -a) for a, b in negative]
            matrix = {}
            for x in columns:
                i = -x[0]
                lift = [(a, (x[0]+a, x[1])) for a in range(max(1, 2*i))]
                def row(y):
                    return sum(c(a)*pairing(z, y) for a, z in lift)
                assert all(row(y) == 0 for y in small)
                if edge:
                    assert all(row(y) == 0 for y in negative)
                for y in columns:
                    matrix[x, y] = row(y)
                    expected = int(x == y)-int(x == rotate(y))
                    if edge and x == mixed[0]:
                        expected += c(2*p)*(int(y == mixed[-1])-int(y == edge[0]))
                    assert row(y) == expected, (n, m, x, y, row(y), expected)
            if edge:
                for x in positive:
                    assert all(pairing(x, y) == 0 for y in small+negative+mixed)

                # Compare the successive normalized columns in Proposition 6.
                corner = edge[0]
                def E(u, v):
                    return sum(a*b*matrix[x, y] for x, a in u.items() for y, b in v.items())
                normalized = [dict.fromkeys(mixed[:j], 1) for j in range(1, len(mixed))]
                last = dict.fromkeys(mixed, 1)
                last[corner] = c(2*p)
                normalized.extend([{corner: 1}, last])
                for j, v in enumerate(normalized):
                    assert E(v, v) == 1 and all(not E(v, u) for u in normalized[:j])
                last[corner] -= E({corner: 1}, last)
                assert last == dict.fromkeys(columns, 1)
                for x in columns:
                    assert E({x: 1}, last) == int(x == mixed[0])
    print(f'C{n}  two-plane rank {len(retained)}  layers {len(hist)}  cycles {n}')


def zero_hecke(n):
    W = list(full_labels(n))
    words = {w: first(w) for w in W}
    same = {}
    for u in W:
        for v in W:
            # Write D_{longest * t} as the key t.
            D = {u: 1}
            end = u
            for i in reversed(words[v]):
                T = Counter()
                for t, a in D.items():
                    if desc(t)[i]:
                        T[right(t, i)] += a
                        T[t] -= a
                D = {t: a for t, a in T.items() if a}
                if end is not None:
                    end = right(end, i) if desc(end)[i] else None
                if not D:
                    assert end is None
                    break
            assert bool(D) == (end is not None)
            if u == v:
                S = desc(inverse(u))
                assert same.setdefault(S, D) == D
    print(f'C{n}  operator pairs {len(W)**2}  descent sets {len(same)}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for rank in range(2, 13):
        checks(rank)
    for rank in range(2, 5):
        zero_hecke(rank)

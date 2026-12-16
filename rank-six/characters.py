"""Exact second check of the reference Euler and twist matrices by Weyl alternation."""

import json
import sys
from collections import Counter
from functools import cache
from math import prod
from pathlib import Path

from flint import fmpz_mat, fmpz_poly

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "anc"))
import flags45 as f


def raw(k):
    f.select(6, k)
    n, d = f.N, f.F
    # Evaluate along the regular cocharacter (1,2,3,4,5,6), t = 1 + x.
    all_roots = [2 * i for i in range(1, 7)] + [
        a for i in range(1, 7) for j in range(1, i) for a in (i - j, i + j)
    ]
    scale = prod(all_roots)

    @cache
    def power(a):
        out = [1]
        for j in range(d + 1):
            out.append(out[-1] * (a - j) // (j + 1))
        return fmpz_poly(out)

    def complement(w):
        tangent = [a + b for i, a in enumerate(w[:k]) for b in w[i:k]]
        tangent += [a + b for a in w[:k] for x in w[k:] for b in (x, -x)]
        unused = Counter(all_roots)
        unused.subtract(map(abs, tangent))
        assert len(tangent) == d and min(unused.values()) >= 0
        neg = [a for a in tangent if a < 0]
        factor = (-1) ** len(neg) * power(sum(neg))
        for a in unused.elements():
            # (1 - t^(-a)) / x
            factor = (
                factor * fmpz_poly([-power(-a)[j] for j in range(1, d + 2)])
            ).truncate(d + 1)
        return factor

    total = [fmpz_mat(n, n), fmpz_mat(n, n)]
    for start in range(0, n, 24):
        left, right, twisted = [], [], []
        for w in f.W[start : start + 24]:
            weight = complement(w)
            line = power(sum(w[:k]))
            l, r, u = [], [], []
            values = {}

            def evaluate(v, values=values, w=w):
                if v not in values:
                    values[v] = sum(a * b for a, b in zip(w, v))
                return values[v]

            for char in f.T:
                freq = Counter()
                for v, multiplicity in char.items():
                    freq[evaluate(v)] += multiplicity
                pos = sum((h * power(j) for j, h in freq.items()), fmpz_poly())
                neg = sum((h * power(-j) for j, h in freq.items()), fmpz_poly())
                weighted = (neg * weight).truncate(d + 1)
                l.append(weighted)
                r.append(pos)
                u.append((weighted * line).truncate(d + 1))
            for j in range(d + 1):
                left.append([x[j] for x in l])
                right.append([x[d - j] for x in r])
                twisted.append([x[j] for x in u])
        b = fmpz_mat(right)
        for j, rows in enumerate((left, twisted)):
            total[j] += fmpz_mat(rows).transpose() * b

    def divide(x):
        q, rem = divmod(int(x), scale)
        assert not rem
        return q

    return [f.S.Matrix([[divide(x) for x in row] for row in a.tolist()]) for a in total]


def check(k):
    g0, g1 = raw(k)
    p = f.normalized(g0.T, f.S.eye(f.N))[:, ::-1]
    gram = p.T * g0 * p
    twist = gram.inv() * p.T * g1 * p
    record = json.loads((HERE / f"ig{k}.json").read_text())
    for key, x in (("euler", gram), ("twist", twist)):
        assert all(y.is_Integer for y in x)
        assert record[key] == [
            {str(i): t for i, t in enumerate(row, 1) if t} for row in f.intlist(x)
        ]
    print(f"IG({k},12)  exact Euler and twist verified", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O or -OO")
    for k in map(int, sys.argv[1:]):
        check(k)

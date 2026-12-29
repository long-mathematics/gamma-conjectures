"""Exact Euler calculations by Weyl alternation, independent of Chern moments."""
from collections import Counter
from functools import cache
from math import prod
from pathlib import Path
import sys

import numpy as np
from flint import fmpz_mat, fmpz_poly
from assemble import restore
from geometry import Space
from reference import status


def raw(X, freq):
    N, k, n, d = X.hdim, X.k, X.n, X.dim
    roots = [2 * i for i in range(1, n + 1)] + [
        z for i in range(1, n + 1) for j in range(1, i) for z in [i-j, i+j]]
    scale = prod(roots)

    @cache
    def power(t):
        b = [1]
        for j in range(d + 1):
            b.append(b[-1] * (t - j) // (j + 1))
        return fmpz_poly(b)

    def complement(w):
        v = [a + b for i, a in enumerate(w[:k]) for b in w[i:k]]
        v.extend(a + b for a in w[:k] for t in w[k:] for b in (t, -t))
        rest = Counter(roots)
        rest.subtract(map(abs, v))
        assert len(v) == d and min(rest.values()) >= 0
        neg = [x for x in v if x < 0]
        q = (-1)**len(neg) * power(sum(neg))
        for a in rest.elements():
            q = (q * fmpz_poly([-power(-a)[j+1] for j in range(d+1)])).truncate(d+1)
        return q

    # The right factor is read in reverse degree to extract [x**d].
    right = fmpz_mat([[power(t)[j] for t in range(-128, 129)] for j in range(d, -1, -1)])
    left = fmpz_mat([[power(-t)[j] for t in range(-128, 129)] for j in range(d+1)])
    total = [fmpz_mat(N, N) for _ in range(2)]
    for start in range(0, N, 24):
        sums = [[], []]
        columns = []
        for i in range(start, min(N, start + 24)):
            a = fmpz_mat(freq[i].tolist()).transpose()
            w = X.W[i]
            q = complement(w)
            b = left * a
            columns.extend((right * a).tolist())
            for j in range(2):
                lower = fmpz_mat([[q[r-s] if r >= s else 0 for s in range(d+1)]
                                  for r in range(d+1)])
                sums[j].extend((lower * b).tolist())
                q = (q * power(sum(w[:k]))).truncate(d+1)
        combined = fmpz_mat(columns)
        for j in range(2):
            total[j] += fmpz_mat(sums[j]).transpose() * combined
    answer = [v / scale for v in total]
    assert all(z * scale == v for z, v in zip(answer, total))
    return answer


def check(X, folder):
    G, L, _ = restore(X, folder)
    freq = np.load(folder / f"weights{X.n}-{X.k}.npy", mmap_mode="r")
    g, h = raw(X, freq)
    # Eliminate against earlier columns, without using the LU routine.
    N = X.hdim
    change = fmpz_mat(N, N)
    for j in range(N):
        change[j, j] = 1
    for i in range(N):
        assert g[i, i] == 1
        for j in range(i + 1, N):
            c = g[i, j]
            if c:
                for t in range(i, N):
                    g[t, j] -= c * g[t, i]
                for t in range(i+1):
                    change[t, j] -= c * change[t, i]
    rev = fmpz_mat(change.transpose().tolist()[::-1]).transpose()
    assert G == rev.transpose() * fmpz_mat(g.transpose().tolist()[::-1]).transpose()
    assert G * L == rev.transpose() * h * rev
    status("Weyl Euler and twist agree", X.n, X.k)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for arg in sys.argv[2:]:
        check(Space(*map(int, arg.split(","))), Path(sys.argv[1]))

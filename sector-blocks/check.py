"""Detect repeated nonzero Euler values by exact cyclic products.

Adapted from local-stokes/kernels.py. Use the pinned environment."""

from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys
from flint import fmpz_mat
from sympy import Poly, cyclotomic_poly, symbols

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "anc"))
from flags45 import first, signed_key


def spectrum(n, k):
    assert 2 <= k <= n
    r = 2 * n + 1 - k
    f = k * (2 * n - k) - k * (k - 1) // 2

    def minimal(x):
        return tuple(sorted(x[:k], key=signed_key)) + tuple(sorted(map(abs, x[k:])))

    W = [[] for _ in range(r)]
    deg = {}
    for I in combinations(range(1, n + 1), k):
        rem = [i for i in range(1, n + 1) if i not in I]
        for signs in product((-1, 1), repeat=k):
            w = minimal([a * b for a, b in zip(I, signs)] + rem)
            deg[w] = len(first(w))
            W[deg[w] % r].append(w)
    assert len(deg) == 2**k * comb(n, k) and max(deg.values()) == f
    index = {w: j for ws in W for j, w in enumerate(ws)}
    B = []
    K = []
    for t, ws in enumerate(W):
        A = fmpz_mat(len(W[(t + 1) % r]), len(ws))
        for col, w in enumerate(ws):
            for i in range(k):
                for j in range(i, n):
                    for sign in (-1, 1) if i < j else (-1,):
                        y = list(w)
                        y[i], y[j] = sign * w[j], sign * w[i]
                        d = 1 if i == j or j >= k else 1 - sign
                        v = minimal(y)
                        if d and deg[v] - deg[w] in (1, 1 - r * d):
                            A[index[v], col] += d
        B.append(A)
        Z, m = A.nullspace()
        K.append(
            fmpz_mat(len(ws), m, [Z[i, j] for i in range(len(ws)) for j in range(m)])
        )
    L = B[0]
    for b in B[1:]:
        L = b * L
    poly = L.charpoly()
    while not poly[0]:
        poly = poly.right_shift(1)
    nonzero = poly.degree() * r
    dim = sum(z.ncols() for z in K)
    assert nonzero + dim == len(deg)
    # Use a cyclic product. The characteristic polynomial away from zero is
    # obtained by the substitution s -> s^r.
    repeat = poly.gcd(poly.derivative()).degree() * r
    # The gcd degree counts multiplicity in excess of one.
    counts = {}
    for factor, mult in poly.factor()[1]:
        counts[mult] = counts.get(mult, 0) + factor.degree()
    assert sum(i * a for i, a in counts.items()) * r == nonzero
    assert sum((i - 1) * a for i, a in counts.items()) * r == repeat
    print(n, k, len(deg), r, dim, sorted(counts.items()), flush=True)
    return dim, counts


def lagrangian(n):
    """Count the signed sums over a cyclotomic field using Kresch--Tamvakis."""
    m = n + 1
    x = symbols("x")
    phi = Poly(cyclotomic_poly(2 * m, x), x)
    sums = Counter()
    for tail in product((-1, 1), repeat=n):
        signs = ((-1) ** tail.count(-1),) + tail
        sums[Poly.from_list(signs[::-1], x).rem(phi)] += 1
    zero = sums.pop(Poly(0, x), 0)
    histogram = Counter(sums.values())
    assert all(z % m == 0 for z in histogram.values())
    return zero, {k: z // m for k, z in histogram.items()}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("n k rank index zero (multiplicity, number of nonzero orbits)")
    for n in (6, 7, 8):
        for k in range(2, n + 1):
            result = spectrum(n, k)
            if k == n:
                assert lagrangian(n) == result
    assert result == (4, {1: 24, 2: 2})
    print("Cyclotomic comparison passed for LG of ranks 6, 7 and 8.")

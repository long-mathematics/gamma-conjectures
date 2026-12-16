"""Exact exterior-power checks of the local Stokes predictions."""

from itertools import combinations
from math import gcd
from collections import Counter

import sympy as s


def inertia(a):
    counts = [0, 0, 0]
    while a.rows:
        n = a.rows
        j = next((i for i in range(n) if a[i, i]), None)
        if j is None:
            ij = next(((i, k) for i, k in combinations(range(n), 2) if a[i, k]), None)
            if ij is None:
                counts[1] += n
                break
            i, j = ij
            a[i, :] += a[j, :]
            a[:, i] += a[:, j]
            j = i
        a.row_swap(0, j)
        a.col_swap(0, j)
        counts[0 if a[0, 0] > 0 else 2] += 1
        a = a[1:, 1:] - a[1:, 0] * a[0, 1:] / a[0, 0]
    return tuple(counts)


def exterior(d, h):
    m = d + h
    order = list(range(0, m, 2)) + list(range(1, m, 2))
    L = s.Matrix(
        m,
        m,
        lambda i, j: int(i == j) - int(bool(i < j and abs(order[i] - order[j]) == 1)),
    )
    subsets = list(combinations(range(m), d))
    A = s.Matrix([[L.extract(I, J).det() for J in subsets] for I in subsets])
    assert A.is_upper and A.det() == 1
    T = A.T.inv() * A
    z = s.Symbol("z")
    n = 2 * (m + 1)
    residues = Counter((2 * sum(I) - d * (d - 1) - d * h) % n for I in subsets)
    expected = s.Poly(1, z)
    for e in s.divisors(n):
        mult = {residues[i] for i in range(n) if n // gcd(i, n) == e}
        assert len(mult) == 1
        expected *= s.Poly(s.cyclotomic_poly(e, z), z) ** mult.pop()
    assert T.charpoly(z).as_expr() == expected.as_expr()
    signs = inertia(A + A.T)
    angles = [(2 * sum(I) - d * (d - 1) - d * h) % (2 * n) for I in subsets]
    counts = Counter(s.sign(n - 2 * min(i, 2 * n - i)) for i in angles)
    assert signs == tuple(counts[v] for v in (1, 0, -1))
    print(
        f"d={d} h={h} rank={len(subsets)} inertia (+,0,-)={signs} determinant={(A + A.T).det()}",
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for d, h in [
        (1, 5),
        (2, 0),
        (2, 1),
        (2, 2),
        (2, 3),
        (3, 1),
        (2, 4),
        (3, 2),
        (3, 3),
        (2, 5),
        (4, 2),
    ]:
        exterior(d, h)

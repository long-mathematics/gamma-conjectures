"""Independent K-theoretic localization at the identity before the reference change."""
from collections import Counter
from functools import cache
from math import prod
from pathlib import Path
import sys

from flint import fmpz_mat, fmpz_poly
from basis import space, dot, read_table
from seeds import restore


def pairings(X, table):
    f, n = X.dim, X.hdim
    whole = Counter(2*sum(a) for a, _ in X.roots)
    den = prod(whole.elements())

    @cache
    def power(a):
        c = [1]
        for j in range(f+1):
            c.append(c[-1]*(a-j)//(j+1))
        return fmpz_poly(c)

    def mul(a, b):
        return (a*b).truncate(f+1)

    def pol(v, sign):
        return sum((k*power(sign*j) for j, k in v.items()), fmpz_poly()).truncate(f+1)

    left, r0, r1 = [], [], []
    for i, w in enumerate(X.W):
        signed = X.tangent(w)
        comp = whole.copy()
        comp.subtract(map(abs, signed))
        assert min(comp.values()) >= 0 and sum(comp.values()) == len(X.roots)-f
        neg = [v for v in signed if v < 0]
        fac = (-1)**len(neg)*power(sum(neg))
        for v in comp.elements():
            fac = mul(fac, fmpz_poly((-power(-v)).coeffs()[1:]))
        twist = power(dot(X.torus, w))
        dual = [pol(t[i], -1) for t in table]
        raw = [mul(fac, pol(t[i], 1)) for t in table]
        plus = [mul(twist, x) for x in raw]
        left.extend([[t[j] for t in dual] for j in range(f+1)])
        for values, rows in ((raw, r0), (plus, r1)):
            rows.extend([[t[f-j] for t in values] for j in range(f+1)])
    left = fmpz_mat(left).transpose()
    matrices = []
    for rows in [r0, r1]:
        A = left*fmpz_mat(rows)
        assert A.nrows() == n and all(a % den == 0 for a in A.entries())
        matrices.append(A/den)
    return matrices


def check(X, folder):
    G, L, _ = restore(X, folder)
    A, B = pairings(X, read_table(X, folder))
    n = X.hdim
    # Sequentially project each new column into the right orthogonal of earlier ones.
    U = fmpz_mat(n, n)
    for i in range(n):
        U[i, i] = 1
    H = A*U
    for i in range(n):
        assert H[i, i] == 1
        for j in range(i+1, n):
            c = H[i, j]
            if c:
                for l in range(n):
                    H[l, j] -= H[l, i]*c
                    U[l, j] -= U[l, i]*c
    assert H == A*U and H.transpose().is_upper_triangular()
    P = fmpz_mat(U.transpose().tolist()[::-1]).transpose()
    assert P.transpose()*A*P == G and P.transpose()*B*P == G*L
    print(X.name, 'ordinary Euler form and twist agree by Weyl localization', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    for name in sys.argv[2:]:
        check(space(name), Path(sys.argv[1]))

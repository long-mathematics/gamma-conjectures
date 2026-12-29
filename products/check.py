"""Exact finite checks for the complete intersection spectrum."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product, permutations
from math import comb, factorial, prod

from flint import fmpz_mat, fmpz_poly, fmpq_mat, fmpq


def shift(v, i, k=1):
    return v[:i]+(v[i]+k,)+v[i+1:]


def multiply(poly, row, bounds=None):
    result = Counter()
    for k, c in poly.items():
        for i, d in enumerate(row):
            if bounds is None or k[i]+1 < bounds[i]:
                result[shift(k, i)] += c*d
    return result


def dimensions(K, d):
    """Adjunction, Gauss-Bonnet and Lefschetz."""
    n = sum(K)-len(K)-len(d)
    assert n >= 3
    b = sum(2*sum(k) < n for k in product(*map(range, K)))
    p = Counter({(0,)*len(K): 1})
    for row in d:
        q = Counter()
        term = p
        for k in range(1, sum(K)):
            term = multiply(term, row, K)
            if not term:
                break
            for v, t in term.items():
                q[v] += t*(-1)**(k-1)
        p = q
    chi = sum(t*prod(comb(m, m-1-x) for m, x in zip(K, a)) for a, t in p.items())
    return n, chi, 2*b+(-1)**n*(chi-2*b)


def diagonal(n):
    return fmpz_mat(n, n, [int(i == j) for i in range(n) for j in range(n)])


def operators(K, d, q=None):
    s = len(K)
    if q is None:
        q = (1,)*s
    assert len(q) == s
    columns = list(zip(*d)) if d else [()]*s
    r = [a-sum(row) for a, row in zip(K, columns)]
    assert len(r) == s and min(r) > 0 and all(len(row) == s and min(row) >= 0 and max(row) > 0 for row in d)
    c = sum(b*prod(map(factorial, col)) for col, t, b in zip(columns, r, q) if t == 1)
    mon = list(product(*map(range, K)))
    N = len(mon)
    I = diagonal(N)
    rel = []
    for i in range(s):
        p = Counter({(0,)*s: 1})
        for row in d:
            for _ in range(row[i]):
                p = multiply(p, row)
        rel.append({k: a*q[i] for k, a in p.items() if q[i]})

    def build(order):
        @cache
        def reduce(v):
            for i in order:
                if v[i] >= K[i]:
                    a = shift(v, i, -K[i])
                    out = Counter()
                    for w, t in rel[i].items():
                        u = tuple(x+y for x, y in zip(a, w))
                        for b, coef in reduce(u).items():
                            out[b] += coef*t
                    return out
            return Counter({v: 1})
        return [fmpz_mat([[reduce(shift(v, j))[u] for u in mon]
                           for v in mon]).transpose() for j in range(s)]

    M = build(range(s))
    assert M == build(range(s-1, -1, -1))
    assert all(x*y == y*x for i, x in enumerate(M) for y in M[:i])
    form = [sum((x*y for x, y in zip(u, M)), fmpz_mat(N, N)) for u in d]
    for i, x in enumerate(M):
        val = I
        for row, y in zip(d, form):
            val = val*(y**row[i])
        assert q[i]*val == x**K[i]
    A = sum((x*y for x, y in zip(r, M)), -c*I)
    return M, A, c


def compute(K, d):
    assert all(min(row) > 0 for row in d)
    M, A, c = operators(K, d)
    n, chi, full = dimensions(K, d)
    Y = fmpz_poly([c, 1])
    P = A.charpoly()
    while P(-c) == 0:
        P, rem = divmod(P, Y)
        assert not rem
    assert P.degree() <= full
    return P, n, chi, c, full


def incidence(m):
    """Chevalley on Fl(1,m) in dimension m+1, via minimal permutations."""
    n = m+1
    def coset(i, j):
        return (i,)+tuple(a for a in range(n) if a not in (i, j))+(j,)
    W = [coset(i, j) for i, j in permutations(range(n), 2)]
    h = [sum(x > y for i, x in enumerate(w) for y in w[i+1:]) for w in W]
    A = fmpz_mat(len(W), len(W))
    for k, w in enumerate(W):
        for a in range(n):
            for b in range(a+1, n):
                deg = int(a == 0)+int(b == m)
                if not deg:
                    continue
                u = list(w)
                u[a], u[b] = u[b], u[a]
                j = W.index(coset(u[0], u[-1]))
                if h[j]-h[k] in (1, 1-m*deg):
                    A[j, k] += m*deg
    return A.charpoly()


def equal_columns(s, K, degrees):
    """Collapse to roots of unity and take the norm by a finite group ring."""
    # Each row is constant. Ratios of x_i to x_1 are Kth roots of unity.
    r = K-sum(degrees)
    D = prod(a**a for a in degrees)
    c = s*prod(map(factorial, degrees)) if r == 1 else 0
    group = list(product(range(K), repeat=s-1))
    N = len(group)
    S = diagonal(N)
    for j, t in enumerate(group):
        for i in range(s-1):
            u = shift(t, i, 1 if t[i]+1 < K else 1-K)
            S[group.index(u), j] += 1
    v = fmpz_poly([c, 1])
    P = (S**K*(r**r*D)).charpoly()
    return P(v**r), v


def test():
    for m in range(2, 8):
        P, _, _, _, full = compute((m+1, m+1), [(1, 1)])
        assert P*fmpz_poly([0, 1])**(full-P.degree()) == incidence(m)
    print('incidence flags, independent Chevalley polynomials, m = 2 through 7')
    for s, K, degrees in [(2, 3, [2]), (2, 4, [1, 1]), (2, 4, [3]),
                          (2, 5, [2, 2]), (3, 3, [2]), (3, 3, [1, 1]),
                          (4, 2, [1]), (5, 2, [1])]:
        P, n, chi, c, full = compute((K,)*s, [(a,)*s for a in degrees])
        R, v = equal_columns(s, K, degrees)
        assert P*v**R.degree() == R*v**P.degree()
        print('equal', s, K, degrees, 'dimension', n, 'Euler', chi,
              'rank', full, 'away', P.degree(), 'shift', c)
        if (s, K, degrees) == (2, 3, [2]):
            assert P == fmpz_poly([-28, 1])*fmpz_poly([8, 1])**2
    for K, d in [((6, 5), [(5, 2)]), ((11, 7), [(4, 2), (6, 2)]),
                 ((4, 5, 3), [(1, 2, 1), (2, 2, 1)])]:
        P, n, chi, c, full = compute(K, d)
        print('mixed', K, d, 'dimension', n, 'Euler', chi, 'rank', full, 'away', P.degree(), 'shift', c)
    # Test the shifted counterexample by a companion quotient in x.
    t = fmpz_poly([0, 1])
    F = 10**6*t**2*(t-1)**4-121
    A = fmpz_mat(6, 6, [int(i == j+1) for i in range(6) for j in range(6)])
    A = fmpq_mat(A)
    for i in range(6):
        A[i, 5] = fmpq(-F[i], F[6])
    I = fmpq_mat(diagonal(6))
    B = A*(A-I)
    assert A**2 == A+B and B**4 == (A+B)*fmpq(121, 10**6)
    assert (A+3*B-I).charpoly()(fmpq(43, 100)) == 0
    g = lambda a: a*(a-1)**2+Q(11, 1000)
    assert g(Q(-1, 50)) < 0 < g(0)
    print('bidegree (1,1), weights 1 and 121/1000000, T 43/100 and a value below -47/50')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    test()

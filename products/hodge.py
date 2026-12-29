"""Hodge-difference multiplicities for smooth intersections in projective products.

Integer implementation of the specialization (u,v)=(-t,-1/t) of the
Katz--Stapledon hypersurface formula on the torus strata of a Cayley equation.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, prod


def choose(S):
    S = tuple(sorted(S))
    for k in range(len(S)+1):
        for A in combinations(S, k):
            yield frozenset(A)


def splits(k, length):
    if length == 1:
        yield (k,)
    else:
        for v in range(k+1):
            for tail in splits(k-v, length-1):
                yield (v,)+tail


def rank(face):
    J, n = face
    return len(J)+sum(x-1 for x in n if x)


def hodge(K, d):
    """Return a dict of p-q to sum h^{p,q}. K is the tuple of vector dimensions."""
    s, l = len(K), len(d)
    assert all(x > 0 for x in K)
    assert all(len(row) == s and min(row) >= 0 and max(row) > 0 for row in d)
    if not l:
        return {0: prod(K)}
    bot = frozenset(), (0,)*s

    @cache
    def active(J):
        return tuple(any(d[j][i] for j in J) for i in range(s))

    def interval(low, high):
        A, m = low
        B, n = high
        for S in choose(B-A):
            J = S | A
            sizes = [range(max(1, a), b+1) if used else (0,)
                     for a, b, used in zip(m, n, active(J))]
            for w in product(*sizes):
                mult = prod(comb(b-a, x-a) for a, x, b in zip(m, w, n))
                yield (J, w), mult

    @cache
    def g(low, high, dual=False):
        n = rank(high)-rank(low)
        if not n:
            return (1,)
        # Recover g from the coefficients above half the rank.
        a = [0]*(n+1)
        for G, mult in interval(low, high):
            if G == (low if dual else high):
                continue
            b = g(G, high, True) if dual else g(low, G)
            e = rank(G)-rank(low) if dual else rank(high)-rank(G)
            for k in range(e+1):
                coeff = mult*comb(e, k)*(-1)**(e-k)
                for j, x in enumerate(b):
                    a[k+j] += coeff*x
        assert all(a[i] == -a[n-i] for i in range(n+1))
        p = tuple(a[n-i] for i in range((n+1)//2))
        assert p[0] == 1 and min(p) >= 0
        return p

    @cache
    def hstar(F):
        if F == bot:
            return (1,)
        J, n = F
        rows = tuple(sorted(J))
        r = rank(F)
        line = []
        for k in range(r):
            total = 0
            for a in splits(k, len(J)):
                total += prod(comb(size-1+sum(w*d[j][i] for j, w in zip(rows, a)),
                                   size-1) for i, size in enumerate(n) if size)
            line.append(total)
        return tuple(sum((-1)**b*comb(r, b)*line[i-b] for b in range(i+1))
                     for i in range(r))

    @cache
    def local(F):
        if F == bot:
            return (1,)
        r = rank(F)
        p = [0]*(r+1)
        for G, m in interval(bot, F):
            for i, x in enumerate(hstar(G)):
                for j, y in enumerate(g(G, F, True)):
                    p[i+j] += m*(-1)**(r-rank(G))*x*y
        assert p == p[::-1] and min(p) >= 0 and p[0] == 0
        return tuple(p)

    def stratum(F):
        r = rank(F)
        if r <= 1:
            return {}
        ans = Counter()
        for G, m in interval(bot, F):
            a = rank(G)
            c = m*(-1)**(r+a)*sum(g(G, F))
            for i, x in enumerate(local(G)):
                ans[2*i-a] += c*x
        return ans

    result = Counter({0: -(l-1)*prod(K)})
    # A torus of positive dimension unused by the chosen rows has E(t)=0.
    for J in choose(range(l)):
        if not J:
            continue
        for n in product(*(range(1, b+1) if u else (0,)
                           for b, u in zip(K, active(J)))):
            m = prod(comb(b, a) if a else b for a, b in zip(n, K))
            for k, v in stratum((J, n)).items():
                result[k] += m*v
    assert all(result[k] == result[-k] and result[k] >= 0 for k in result)
    return {k: result[k] for k in sorted(result) if result[k]}


def face_hodge(K, d, A):
    """Retain exactly the equations supported on A."""
    I = tuple(sorted(A))
    return hodge(tuple(K[i] for i in I),
                 [tuple(row[i] for i in I) for row in d
                  if all(not v or j in A for j, v in enumerate(row))])


def test():
    for label, K, d, p in [
        ('four points', (2, 3), [(1, 2)], {0: 7}),
        ('elliptic blowup', (2, 4), [(1, 2)], {-1: 1, 0: 6, 1: 1}),
        ('incidence over blowup', (2, 4, 4), [(1, 2, 0), (0, 1, 1)],
         {-1: 3, 0: 18, 1: 3}),
        ('cubic threefold', (5,), [(3,)], {-1: 5, 0: 4, 1: 5}),
        ('cubic fourfold', (6,), [(3,)], {-2: 1, 0: 25, 2: 1}),
        ('two quadrics', (4,), [(2,), (2,)], {-1: 1, 0: 2, 1: 1}),
        ('product of elliptic curves', (4, 4),
         [(2, 0), (2, 0), (0, 2), (0, 2)], {-2: 1, -1: 4, 0: 6, 1: 4, 2: 1}),
        ('star', (6, 2, 2, 2), [(1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1)],
         {0: 24}),
    ]:
        got = hodge(K, d)
        assert got == p, (label, got)
        print(label, got)
    from check import dimensions
    cases = [
        ((3, 4, 3), [(1, 1, 1), (1, 2, 1)]),
        ((4, 4), [(2, 1), (1, 2)]),
        ((4, 5), [(2, 2), (1, 2)]),
        ((5, 4), [(2, 1), (1, 1), (1, 1)]),
        ((6, 5), [(5, 2)]),
        ((4, 4, 4), [(2, 1, 0), (0, 1, 2), (1, 0, 1)]),
    ]
    for K, d in cases:
        p = hodge(K, d)
        _, chi, full = dimensions(K, d)
        assert sum((-1 if t % 2 else 1)*x for t, x in p.items()) == chi
        if all(min(row) for row in d):
            assert sum(p.values()) == full
        print('degrees', d, 'Euler', chi, 'total', sum(p.values()), p)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    test()

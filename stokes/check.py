"""Finite integer and denominator tests for product descent. Standard library only."""
from collections import defaultdict
from math import gcd
from itertools import product


def blocks(groups, shear, denominator):
    # Image projectors of a coordinate splitting with a rational change
    # of basis I + shear/denominator * e_ij joining the last two groups.
    # 'groups' lists the exponent at each coordinate, largest first.
    n = len(groups)
    i = next(k for k in range(n-1, -1, -1) if groups[k] != groups[-1])
    j = n-1
    assert denominator > 0
    projectors = {}
    for label in sorted(set(groups)):
        terms = {(k, k): denominator for k in range(n) if groups[k] == label}
        a = shear*(int(groups[j] == label)-int(groups[i] == label))
        if a:
            terms[i, j] = a
        projectors[label] = terms
    check_system(projectors, denominator, n)
    return projectors


def multiply(A, B):
    out = defaultdict(int)
    for (i, k), a in A.items():
        for (h, j), b in B.items():
            if h == k:
                out[i, j] += a*b
    return {k: v for k, v in out.items() if v}


def scaled(A, c):
    return {k: v*c for k, v in A.items() if c*v}


def add(items):
    out = defaultdict(int)
    for A in items:
        for key, value in A.items():
            out[key] += value
    return {k: v for k, v in out.items() if v}


def check_system(system, d, n):
    assert add(system.values()) == {(i, i): d for i in range(n)}
    for i, A in system.items():
        assert A
        for j, B in system.items():
            assert multiply(A, B) == scaled(A, d) if i == j else not multiply(A, B)


def tensor(A, B, n):
    return {(n*i+s, n*j+t): a*b for (i, j), a in A.items() for (s, t), b in B.items()}


def integral(system, d):
    return all(v % d == 0 for part in system.values() for v in part.values())


def pair(left, right, a, b):
    h, k = a
    l, m = b
    d = k*m
    size = len(right)
    P, Q = blocks(left, h, k), blocks(right, l, m)
    bins = defaultdict(list)
    for i, A in P.items():
        for j, B in Q.items():
            bins[i+j].append(tensor(A, B, size))
    assert max(map(len, bins.values())) > 1
    R = {u: add(L) for u, L in bins.items()}
    check_system(R, d, len(left)*size)
    assert integral(R, d) == (integral(P, k) and integral(Q, m))
    assert integral(R, d) == (h % k == 0 and l % m == 0)
    # Recover the extreme pair directly from partial traces.
    i0, j0 = max(P), max(Q)
    A0, B0 = P[i0], Q[j0]
    D = R[i0+j0]
    trP, trQ = defaultdict(int), defaultdict(int)
    for (s, t), v in D.items():
        i, p = divmod(s, size)
        j, q = divmod(t, size)
        if p == q:
            trP[i, j] += v
        if i == j:
            trQ[p, q] += v
    assert add([trP]) == scaled(A0, m*right.count(j0))
    assert add([trQ]) == scaled(B0, k*left.count(i0))
    IX = {(i, i): 1 for i in range(len(left))}
    IY = {(i, i): 1 for i in range(size)}
    for i, A in P.items():
        assert multiply(R[i+j0], tensor(IX, B0, size)) == scaled(tensor(A, B0, size), m)
    for j, B in Q.items():
        assert multiply(R[i0+j], tensor(A0, IY, size)) == scaled(tensor(A0, B, size), k)
    return integral(R, d), all(x % d == 0 for x in D.values())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    choices = [(h, k) for k in range(1, 6) for h in range(-3, 4) if gcd(h, k) == 1]
    for A, B in [([1, -1], [1, -1]),
                 ([2, 1, 0], [2, 1, 0]),
                 ([3, 3, 2, 1, 1], [2, 1, 1, 0])]:
        counts = [pair(A, B, p, q) for p, q in product(choices, repeat=2)]
        print('exponents', A, 'x', B, 'pairs', len(counts), 'integral', counts.count((True, True)),
              'extreme integral but splitting fails', counts.count((False, True)))

"""Finite fiber checks for the loss inequality on partial flag varieties."""
from fractions import Fraction as Q
from math import factorial

from factors import cartan, positive, Quotient, residue, fmpz_mat


def cases():
    for N in range(6, 11):
        for k in range(2, N//2+1):
            yield 'A', N-1, k
    for K in range(4, 9):
        for k in range(2, K-1):
            N = K+k+1
            assert N-2*k >= 3
            yield ('B' if N % 2 else 'D'), N//2, k
    yield 'D', 5, 5
    yield 'D', 6, 6
    for K in range(4, 11):
        for k in range(2, K):
            if (K+k) % 2:
                yield 'C', (K+k-1)//2, k
    for n in range(6, 9):
        C = cartan('E', n)
        roots = positive(C)
        for i in range(n):
            tangent = [x for x, _ in roots if x[i]]
            K = sum(sum(a*b for a, b in zip(C[i], x)) for x in tangent)
            S = sum(x[i] for x in tangent)
            if 7*K*(S-K+1) < 33*S:
                yield 'E', n, i+1
    for k in range(1, 5):
        yield 'F', 4, k
    yield 'G', 2, 2


def test(kind, n, k):
    X = Quotient(kind, n, k)
    M = residue(X, 1)
    g = int(residue(X, 0)[0, 0])
    sigma = int(M[0, 0])
    assert sigma >= 3*g > 0
    v = fmpz_mat([[1]]*M.nrows())
    for step in range(41):
        w = M*v
        assert all(x > 0 for x in v.entries())
        if all(7*x >= 40*g*y for x, y in zip(w.entries(), v.entries())):
            print(X.name, X.r, g, sigma, 'step', step, 'minimum surplus',
                  min((7*w-40*g*v).entries()))
            return
        v = w
    raise AssertionError(X.name)


def upper(x):
    n = 10
    assert 0 < x < 1
    return (sum(x**k/factorial(k) for k in range(n)) +
            x**n/factorial(n)/(1-x/(n+1)))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    assert upper(Q(7, 10)) < Q(41, 20)
    assert upper(Q(2, 3)) < Q(41, 21)
    assert Q(7, 10)-1+Q(20, 21) < Q(2, 3)
    print('two strict exponential bounds')
    for case in cases():
        test(*case)
    print('checked', len(list(cases())), 'fibers')

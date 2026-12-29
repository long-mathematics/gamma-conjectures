"""Two computations of the Euler polynomial in the Fano-base module."""
from functools import cache
from itertools import combinations, product
from math import prod

from flint import fmpz_mat
from sympy import Poly, symbols, resultant

x, y, u = symbols("x y u")


def grassmannian(N, k):
    # Add one box, or wrap the largest bead if 0 is vacant.
    labels = list(combinations(range(N), k))
    edges = []
    for S in labels:
        col = []
        for a in S:
            j = (a+1) % N
            if j in S:
                continue
            target = tuple(sorted(set(S)-{a} | {j}))
            col.append((int(j == 0), labels.index(target)))
        edges.append(col)
    return edges


def power(N, k):
    labels = list(product(range(N), repeat=k))
    edges = []
    for S in labels:
        col = []
        for j in range(k):
            target = list(S)
            target[j] = (target[j]+1) % N
            col.append((int(target[j] == 0), labels.index(tuple(target))))
        edges.append(col)
    return edges


def fixture(N, edges, degrees, q1, q2):
    n = len(edges)
    B = len(degrees)
    h = N-sum(degrees)
    assert h > 0
    L = prod(y-a*x for a in degrees)
    P = prod((y-a*x)**a for a in degrees)
    replacements = [Poly(z, x, y).terms() for z in (1, q1*P, q2+y**B-L)]

    @cache
    def reduce(i, j, z):
        if i == 0 and j < B:
            return ((z*B+j, 1),)
        out = {}
        if j >= B:
            parts = [(2, z)]
            di, dj = 0, -B
        else:
            parts = edges[z]
            di, dj = -1, 0
        for step, target in parts:
            for (r, s), factor in replacements[step]:
                for row, val in reduce(i+di+r, j+dj+s, target):
                    out[row] = out.get(row, 0) + int(factor)*val
        return tuple((idx, val) for idx, val in out.items() if val)

    def operator(i, j):
        mat = fmpz_mat(n*B, n*B)
        for col in range(n*B):
            for row, val in reduce(i, col % B+j, col//B):
                mat[row, col] = val
        return mat

    X, Y = operator(1, 0), operator(0, 1)
    assert X*Y == Y*X
    assert (X**2)*Y == operator(2, 1)
    assert X**B == operator(B, 0)
    assert Y**B == operator(0, B)
    direct = (h*X+B*Y).charpoly()

    # Eliminate the fiber variable. This uses just the ordinary base spectrum.
    C = fmpz_mat(n, n)
    for i, terms in enumerate(edges):
        for _, a in terms:
            C[a, i] += 1
    polynomial = C.charpoly()
    A = 0
    for i in range(n+1):
        if polynomial[i]:
            assert (n-i) % N == 0
            A += int(polynomial[i])*x**i*(q1*P)**((n-i)//N)
    A = A.subs(y, (u-h*x)/B)
    R = (L-q2).subs(y, (u-h*x)/B)
    eliminated = Poly(resultant(A, R, x), u).monic()
    assert eliminated.degree() == n*B
    assert all(eliminated.nth(i) == int(direct[i]) for i in range(n*B+1))
    return n*B, min(i for i in range(n+1) if polynomial[i])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    total = 0
    for N, k, deg, fn in (
        (3, 2, (0, 1, 1), power),
        (4, 2, (0, 1, 2), power),
        (4, 2, (0, 0, 1), grassmannian),
        (5, 2, (0, 1, 1, 2), grassmannian),
        (6, 3, (0, 1, 2, 2), grassmannian),
        (6, 2, (0, 0, 2, 3), grassmannian),
    ):
        for q1, q2 in ((1, 1), (-2, 3), (2, 0), (0, 1)):
            dim, zero = fixture(N, fn(N, k), deg, q1, q2)
            total += dim
        print(fn.__name__, N, k, deg, 'rank', dim, 'base zero', zero)
    print('total degrees', total)

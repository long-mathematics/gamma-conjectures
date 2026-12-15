"""Independent exact prefix test for IFl(1,2;2n), using SymPy.

Run python check_windings.py 2 3 4 5 6. The code uses the full Euler
matrix and root exchange on the two-step flag. It does not use the
Schur complement formula from the proof to evaluate any prefix.
"""

import argparse
from functools import cache
from itertools import combinations
from math import lcm, prod

from sympy import Matrix, zeros
from sympy.matrices.normalforms import hermite_normal_form


def weyl(v):
    return prod(v) * prod(x*x - y*y for x, y in combinations(v, 2))


@cache
def line_chi(n, a, b):
    """Weyl polynomial for the virtual character with weight (a,b,0,...)."""
    rho = list(range(n, 0, -1))
    weight = [n+a, n-1+b, *rho[2:]]
    value, remainder = divmod(weyl(weight), weyl(rho))
    assert not remainder
    return value


def order(N):
    return sorted(range(1-N//2, N//2+1), key=lambda x: (abs(x), -x))


@cache
def raw(n):
    return [(i, j) for j in order(2*n-2) for i in order(2*n)]


@cache
def gram(n):
    # Twisting all raw basis elements by x^m preserves this matrix.
    return Matrix([[line_chi(n, c-a, d-b) for c, d in raw(n)]
                   for a, b in raw(n)])


def fixed_basis(n, m):
    """Integral basis of the fixed lattice adapted to raw prefix spans."""
    # Pair v - swap(v) against each raw basis member. The fixed lattice
    # equals q^*K(Z), by the rank-two projective bundle formula and
    # torsion freeness. Its rank is half the rank of K(Y).
    D = Matrix([[line_chi(n, c-a, d-b) - line_chi(n, d-a-m, c-b+m)
                 for c, d in raw(n)] for a, b in raw(n)])
    B = Matrix.hstack(*D.nullspace())
    assert 2*B.cols == B.rows
    # Echelon form with last nonzero coordinates ascending. At each
    # pivot the columns so far span the fixed part of that raw prefix.
    T, pivots = B[::-1, :].T.rref()
    V = T.T[::-1, ::-1]
    lengths = [D.cols-i for i in reversed(pivots)]
    # Integral vectors V*t correspond to the dual of the row lattice of
    # V. Obtain a lower triangular column basis L for that lattice by
    # reversing orders before and after Hermite reduction. Multiplication
    # by L^{-T} on the right preserves every column prefix.
    scale = lcm(*(int(x.q) for x in V))
    rows = (V.T[::-1, :]*scale).applyfunc(int)
    L = hermite_normal_form(rows)[::-1, ::-1]/scale
    assert L.is_lower
    K = V*L.inv().T
    assert all(x.is_Integer for x in K)
    assert D*K == zeros(D.rows, K.cols)
    return lengths, K


def check(n, m):
    """Return the first failing (prefix length, rank, determinant), or None."""
    lengths, K = fixed_basis(n, m)
    C = K.T*gram(n)*K
    # Until failure, every preceding leading minor has determinant +1.
    for rank, length in enumerate(lengths, 1):
        det = C[0, 0]
        if det != 1:
            return length, rank, int(det)
        C = C[1:, 1:] - C[1:, :1]*C[:1, 1:]
    return None


def sweep(n):
    assert n >= 2
    accepted = []
    for m in range(-n-2, n+3):
        failure = check(n, m)
        print(f"C{n}  m={m:3}  {failure or 'pass'}", flush=True)
        if failure is None:
            accepted.append(m)
    assert accepted == list(range(-(n//2)-1, (n+1)//2+1))
    print(f"C{n}  all tests agree, accepted {accepted}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ranks", nargs="*", default=[2, 3, 4], type=int)
    for rank in parser.parse_args().ranks:
        sweep(rank)

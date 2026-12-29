"""Exact noncommutative test of the projections in (31)–(32)."""
from math import factorial

from flint import fmpq, fmpq_mat

I = fmpq_mat([[1, 0], [0, 1]])
Z = 0*I
L = fmpq_mat([[0, 1], [0, 0]])
C = [L, fmpq_mat([[0, 0], [1, 0]]), fmpq_mat([[1, -2], [2, 0]])]

# Every term h^d z^k satisfies 3d+k >= 0. Both cutoffs define ideals.
H = 7
W = 3*H + 6
unit = {(0, 0): I}

def add(A, B, sign=1):
    T = A.copy()
    for p, b in B.items():
        T[p] = T.get(p, Z) + sign*b
    return {p: a for p, a in T.items() if a != Z}

def mul(*args):
    T = args[0]
    for B in args[1:]:
        V = {}
        for (d, k), a in T.items():
            for (e, j), b in B.items():
                p = (d+e, k+j)
                assert 3*(d+e)+k+j >= 0
                if d+e <= H and 3*(d+e)+k+j <= W:
                    V[p] = V.get(p, Z) + a*b
        T = {p: a for p, a in V.items() if a != Z}
    return T

def proj(T, positive=True):
    return {(d, k): a for (d, k), a in T.items() if (k >= 0) == positive}

def transport(inverse):
    M = unit.copy()
    for d in range(1, H+1):
        for j in range(1, 3*d+1):
            B = M.get((d, 1-j), Z)
            A = B*L-L*B
            for e in range(1, min(d+1, len(C))):
                U = M.get((d-e, 1-j), Z)
                A += -C[e]*U if inverse else U*C[e]
            if A != Z:
                M[d, -j] = A*fmpq(1, d)
    return M

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    M, N = transport(False), transport(True)
    assert mul(M, N) == mul(N, M) == unit
    P, Q = unit.copy(), unit.copy()
    for k in range(1, W+1):
        P[0, k] = factorial(k)*fmpq_mat([[k, 1], [(-1)**k, k % 2]])
        Q[0, k] = -sum((P[0, j]*Q[0, k-j] for j in range(1, k+1)), Z)
    assert mul(P, Q) == mul(Q, P) == unit
    B = P.copy()
    for _ in range(H):
        B = add(P, mul(P, proj(mul(Q, M, proj(mul(N, B), False)))))
    D = proj(mul(N, B))
    assert proj(mul(M, D)) == B
    assert proj(mul(Q, M, D)) == unit
    direct = P.copy()
    for d in range(1, H+1):
        residual = proj(mul(Q, M, direct))
        error = {p: a for p, a in residual.items() if p[0] == d}
        direct = add(direct, mul(P, error), -1)
    assert direct == D and D != proj(mul(N, P))
    print('factorization order', H, 'last z degree', W-3*H,
          'nonzero matrix coefficients', len(D), 'both recursions agree')

"""Exact tests of the face formula and the two-point correspondence."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import prod

from flint import fmpz_mat, fmpz_poly

from check import diagonal, operators
from hodge import face_hodge


def subsets(S):
    S = tuple(sorted(S))
    for k in range(len(S)+1):
        yield from map(frozenset, combinations(S, k))


def face_formula(K, d, q, h):
    """Return the monic Euler characteristic polynomial, the full box and weights."""
    D = frozenset(range(len(K)))
    _, whole, c = operators(K, d, q)
    P = whole.charpoly()

    def size(A):
        return prod(K[i] for i in A)
    a = {D-A: sum((-1)**len(A-B)*size(A-B)*h(B) for B in subsets(A))
         for A in subsets(D)}
    for U in subsets(D):
        assert sum(size(V-U)*a[V] for V in a if V >= U) == h(D-U)

    assert a[D] in (0, 1)
    num, den = P**a[D], fmpz_poly([1])
    for V in subsets(D):
        if V == D or not a[V]:
            continue
        if not V:
            F = fmpz_poly([c, 1])
        else:
            def take(x):
                return tuple(x[i] for i in sorted(V))
            rows = [take(row) for row in d if any(take(row))]
            _, M, subshift = operators(take(K), rows, take(q))
            F = (M+(subshift-c)*diagonal(size(V))).charpoly()
        if a[V] > 0:
            num *= F**a[V]
        else:
            den *= F**(-a[V])
    F, rem = divmod(num, den)
    assert not rem and F.degree() == h(D) and F[F.degree()] == 1
    return F, P, {tuple(sorted(V)): t for V, t in a.items() if t}


def toric(l, m, q):
    """Jacobian algebra in unshifted divisors. Index 0 is the fiber coordinate."""
    f = m-l
    basis = list(product(range(f), *([range(2)]*l)))
    N = len(basis)
    pos = {v: i for i, v in enumerate(basis)}

    def inc(v, i, k=1):
        return v[:i]+(v[i]+k,)+v[i+1:]

    @cache
    def reduce(v):
        # Use z^f before y_i^2 for a separate order from the product calculation.
        out = Counter()
        if v[0] >= f:
            for S in subsets(range(1, l+1)):
                if S:
                    w = inc(v, 0, -len(S))
                    for i in S:
                        w = inc(w, i)
                    m1 = (-1)**(len(S)+1)
                else:
                    w = inc(v, 0, -f)
                    m1 = q[0]
                for u, b in reduce(w).items():
                    out[u] += m1*b
            return out
        for i in range(1, l+1):
            if v[i] >= 2:
                w = inc(v, i, -2)
                for j, a in ((0, q[i]), (i, -q[i])):
                    for u, b in reduce(inc(w, j)).items():
                        out[u] += a*b
                return out
        return {pos[v]: 1}

    matrices = []
    for i in range(l+1):
        A = fmpz_mat(N, N)
        for j, v in enumerate(basis):
            for k, b in reduce(inc(v, i)).items():
                A[k, j] = b
        assert all(A*B == B*A for B in matrices)
        matrices.append(A)
    z = matrices[0]
    T = z**(m-2*l)
    for i, y in enumerate(matrices[1:], 1):
        assert y*y == q[i]*(z-y)
        T *= z-y
    assert T == q[0]*diagonal(N)
    return sum(matrices[1:], f*z).charpoly()


def stars():
    for l, m in ((2, 4), (2, 7), (3, 6), (3, 8), (4, 8), (4, 10), (5, 10)):
        K = (m,)+(2,)*l
        d = [(1,)+tuple(int(i == j) for i in range(l)) for j in range(l)]

        def h(A):
            k = len(A-{0})
            return 2**k*((m-k) if 0 in A else 1)
        D = set(range(l+1))
        expected = {tuple(sorted(D-{0, i})): -2 for i in range(1, l+1)}
        expected[tuple(range(l+1))] = 1
        for q in ((1,)*(l+1), tuple(range(2, l+3)), (0,)+(1,)*l, (1,)+(0,)*l):
            F, _, a = face_formula(K, d, q, h)
            assert a == expected
            assert F == toric(l, m, q)
            if m == 2*l and min(q) == max(q) == 1:
                assert F(-l) == 0
        print('star', l, m, 'rank', F.degree(), 'four parameter tests agree')


def blowup():
    # Picard coordinates h, e_1,...,e_4, with the four points in general position.
    Q = fmpz_mat([[int(i == j)*(1 if i == 0 else -1) for j in range(5)] for i in range(5)])
    I = diagonal(5)
    h, *E = [fmpz_mat(5, 1, [int(i == j) for j in range(5)]) for i in range(5)]
    H = 2*h-sum(E, fmpz_mat(5, 1))
    def pair(x, y):
        return x*y.transpose()*Q
    def corr(curves):
        return sum((pair(t, t) for t in curves), fmpz_mat(5, 5))
    lines = [h-a-b for a, b in combinations(E, 2)]
    for axis, curves in enumerate((E, lines)):
        for t in curves:
            assert tuple((u.transpose()*Q*t)[0, 0] for u in (H, h)) == (
                1-axis, axis)
    assert corr(E)+I == pair(h, h)
    assert corr(lines)+2*I == pair(h, H)+pair(H, h)+pair(H, H)
    print('four exceptional curves and six strict transforms, both divisor correspondences agree')


def incidence():
    K = (2, 4, 4)
    d = ((1, 2, 0), (0, 1, 1))
    def h(A):
        if len(A) == 3:
            return 24
        if A == {1, 2}:
            return 12
        return prod(K[i] for i in A)
    t = fmpz_poly([0, 1])
    pieces = {A: face_hodge(K, d, A) for A in subsets(range(len(K)))}
    assert all(sum(u.values()) == h(A) for A, u in pieces.items())
    for q in ((1, 1, 1), (2, 3, 7), (0, 0, 1), (1, 0, 0), (0, 3, 0)):
        F, P, a = face_formula(K, d, q, h)
        assert a == {(0, 1, 2): 1, (0,): -4}
        c = q[0]+2*q[1]
        assert P == F*((t+c)*(t+c-q[0]))**4
        expected = (t+c)**3-27*q[2]
        parts = {j: face_formula(K, d, q, lambda A: pieces[A].get(j, 0))[0]
                 for j in (-1, 0, 1)}
        assert parts[1] == parts[-1] == expected
        assert parts[0]*expected**2 == F
        if q == (1, 1, 1):
            assert F(-3) != 0 and P.degree()-4 > h({0, 1, 2})
            print('incidence over elliptic blowup, full rank 24, naive count away from shift 28')
        if q == (0, 0, 1):
            assert F == (t**3-27)**8
    print('five exact incidence tests, including the odd factor')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    blowup()
    incidence()
    stars()

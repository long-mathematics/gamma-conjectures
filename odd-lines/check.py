"""Finite cross-checks for odd orthogonal two-planes. Requires python-flint."""
from itertools import combinations
from pathlib import Path
from math import factorial
import sys

from flint import fmpq, fmpz_mat, fmpz_poly

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'homogeneous'))
from rootdata import Quotient


def selected(n):
    """Scale the test angles by 4*N/pi and take r*theta/pi = 1/4."""
    N, r = 2*n-1, 2*n-2
    both = []
    keys = set()
    corrections = 0
    for sign, window, ell in [(0, range(1-n, n), 1), (1, range(1, N+1), n)]:
        actual = set()
        for a in window:
            for b in range(a, window.stop):
                d, m = b-a, a+b
                angle = 4*(1-m+sign*r)+1
                if 2*d > N:
                    angle += 4*N
                absolute = abs((angle+4*N) % (8*N)-4*N)
                assert absolute != 2*r
                if absolute < 2*r:
                    actual.add((a, d))
        expected = set()
        for d in range(n):
            for m in range(3-n+sign*r, n+1+sign*r):
                if (m-d) % 2:
                    continue
                expected.add(((m-d)//2, d))
                radius = 0 if 3*d == N else d
                key = radius, (1-m) % (2*r)
                assert key not in keys
                keys.add(key)
        assert len(expected) == r*n//2 and actual == expected
        for k, d in actual:
            if d:
                continue
            for a in (range(k+1, ell) if k < ell else range(ell, k)):
                assert (min(k, a), abs(k-a)) in actual and 3*abs(k-a) < N
                assert abs(4*(1+sign*r-a-k)+1) < abs(4*(1+sign*r-2*k)+1)
                corrections += 1
        both.extend(actual)
    assert len(keys) == r*n
    return set(both), corrections


def helix(n, pairs):
    r, cut = 2*n-2, 3-n
    start = 2-n
    sequence = [(q, d) if d else (q+1, 0)
                for q in range(start, start+r) for d in list(range(1, n))+[0]]

    def total(item):
        k, d = item
        return 2*k+d

    def check_swaps(seq):
        for (k, d), (b, e) in combinations(seq, 2):
            if 2*k+d <= 2*b+e:
                continue
            assert d > 0
            if e > 0:
                # Twice the shifted second coordinate of every summand.
                trailing = range(1, 2*n-4, 2)
                for c in range(min(d, e)):
                    assert 2*(b-k-d+1+c)+2*n-3 in trailing
            else:
                assert 2*(n+b-1-k-d) in range(2, 2*n-3, 2)

    if n <= 18:
        check_swaps(sequence)
    sequence.sort(key=total)
    kept = [x for x in sequence if total(x) >= cut]
    moved = [(k+r, d) for k, d in sequence if 2*k+d < cut]
    if n <= 18:
        check_swaps(kept+moved)
    sequence = sorted(kept+moved, key=total)
    assert len(sequence) == len(pairs) and set(sequence) == pairs
    assert total(sequence[r*n//2-1]) == n and total(sequence[r*n//2]) == n+1


def powers(X):
    """Compare H^r on one degree with the polynomial from ordered root ratios."""
    n, r = X.n, X.r
    N = 2*n-1
    assert X.dim == 2*N-3 and r == N-1 and all(len(b) == n for b in X.blocks)
    block = fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    for A in X.Ar:
        assert all(v % r == 0 for v in A.entries())
        block = (A/r)*block
    x = fmpz_poly([0, 1])
    mod = fmpz_poly([1]*N)
    factor = -4*(1+x)**N % mod
    cols = [(factor*x**j) % mod for j in range(N-1)]
    B = fmpz_mat([[v[i] for v in cols] for i in range(N-1)])
    P = block.charpoly()
    assert P**2 == (x+4)**2*B.charpoly()
    assert P[0] and P.gcd(P.derivative()).degree() == 0
    return P


def series(X, count):
    """Compute the scalar J from the small connection in the Schubert basis."""
    N = 2*X.n-1
    def harmonic(j):
        return sum((fmpq(1, i+1) for i in range(j)), fmpq(0))

    F = [fmpq(factorial(2*d), factorial(d)**(N+2)) for d in range(count+1)]
    L = [2*harmonic(2*d)-(N+2)*harmonic(d) for d in range(count+1)]
    columns = [[] for _ in X.h]
    for j, b in enumerate(X.h):
        for i, a in enumerate(X.h):
            if X.A[i, j]:
                d, rem = divmod(b+1-a, X.r)
                assert not rem and X.A[i, j] % X.r == 0
                assert d in (0, 1, 2) and (d or i > j)
                columns[j].append((i, d, X.A[i, j]//X.r))
    row = [[fmpq(j == 0) for j in range(X.hdim)]]
    for m in range(1, count+1):
        row.append([fmpq(0)]*X.hdim)
        for j in reversed(range(X.hdim)):
            row[m][j] = sum((c*row[m-d][i] for i, d, c in columns[j] if d <= m),
                            fmpq(0))/m
        value = (-1)**m*factorial(m)*sum(
            F[a]*F[m-a]*(1+(2*a-m)*L[a]) for a in range(m+1))
        assert row[m][0] == value


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    moves = 0
    for n in range(3, 101):
        pairs, count = selected(n)
        helix(n, pairs)
        moves += count
    print('windows and rotated blocks 3..100, spinor corrections', moves)
    print('all adjacent inversion tests through rank 18')
    for n in range(3, 13):
        X = Quotient('B', n, 2)
        P = powers(X)
        series(X, 10)
        print('B', n, 'rank', X.hdim, 'trace H^r on degree zero', -P[n-1],
              'scalar J through degree 10')

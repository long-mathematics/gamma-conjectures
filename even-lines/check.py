"""Exact tests for even orthogonal two-planes. Requires python-flint."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys

from flint import fmpz_mat, fmpz_poly

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'odd-lines'))
from check import series, Quotient


def cubic(N):
    # The coefficient recurrence specializes polynomial expressions in N.
    def p(i, j):
        h = -Q(N, 2)-i
        a = [1]+[0]*j
        for m in range(N+1):
            a = [1]+[a[k]+(h+m-k+1)*a[k-1] for k in range(1, j+1)]
        return a[j]
    a = Q((N+1)*(N+2), 24)
    b = (a*a+2*a)/2
    diff = Q(3*(N+1)*(N+2)*(N-6)*(N+3), 640)
    c = (a*b+4*b-diff)/3
    coeff = [1, a, b, c]
    for k in range(1, 4):
        assert N*k*coeff[k] == sum(coeff[i]*p(i, k+1-i) for i in range(k))

    # Independent expansion of the cubic table in Q[X]/(X^2-X+1).
    # alpha^j-alpha^(-j) divided by alpha-alpha^(-1), and alpha^j+alpha^(-j).
    diffpow = [0, 1, 1, 0, -1, -1]
    sumpow = [2, 1, -1, -2, -1, 1]
    def pair(k):
        total = Q(0)
        for i in range(k+1):
            j = k-i
            total += coeff[i]*coeff[j]*sumpow[(j-i) % 6]/Q(2)
        for i in range(k):
            j = k-1-i
            total += coeff[i]*coeff[j]*(j-i)*diffpow[(j-i) % 6]/Q(2)
        return total
    assert [pair(k) for k in range(4)] == [1, a, b-a, c-2*b+diff]


def windows(n):
    N, r = 2*n-2, 2*n-3
    seq = []
    repeats = 0
    for sigma, K, ell in [(0, range(2-n, n), 1), (1, range(1, N+1), n-1)]:
        labels = set()
        rates = {}
        for a in K:
            for b in range(a, K.stop):
                d, m = b-a, a+b
                if 2*d == N:
                    continue
                angle = 4*(1-m+sigma*r)+1
                if 2*d > N:
                    angle += 4*N
                if abs((angle+4*N) % (8*N)-4*N) < 2*r:
                    labels.add((a, d))
                    rates.setdefault((0 if 3*d == N else d, m), []).append((a, d))
        expected = {((m-d)//2, d) for m in range(3-n+sigma*r, n+sigma*r)
                    for d in range(n-1) if (m-d) % 2 == 0}
        assert labels == expected
        for k, d in labels:
            seq.append((k, d))
            if d:
                continue
            seq.append((k, -1))
            for a in (range(k+1, ell) if k < ell else range(ell, k)):
                assert (min(k, a), abs(a-k)) in labels and 3*abs(a-k) < N
                assert abs(4*(1+sigma*r-a-k)+1) < abs(4*(1+sigma*r-2*k)+1)
        for (radius, m), group in rates.items():
            if len(group) > 1:
                assert not radius and 3*max(d for _, d in group) == N
                assert len(group) == 2
                repeats += 1
    assert repeats == (r if N % 3 == 0 else 0)
    assert len(seq) == len(set(seq)) == r*n
    return set(seq), repeats


def helix(n, labels):
    r = 2*n-3
    def m(k, d):
        return 2*k+max(d, 0)
    def check_order(seq):
        for (k, d), (b, e) in combinations(seq, 2):
            if m(k, d) < m(b, e):
                continue
            if d <= 0:
                assert k == b and e <= 0
            elif e > 0:
                assert b > k
                for j in range(min(d, e)):
                    assert abs(n-2+b-k-d+1+j) in range(n-2)
            else:
                assert abs(2*n-1+2*(b-1-k-d)) in range(1, 2*n-4, 2)
    start = 2-n
    seq = [(q, d) if d > 0 else (q+1, d)
           for q in range(start, start+r) for d in list(range(1, n-1))+[0, -1]]
    if n <= 18:
        check_order(seq)
    seq.sort(key=lambda x: m(*x))
    kept = [x for x in seq if m(*x) >= 3-n]
    moved = [(k+r, d) for k, d in seq if m(k, d) < 3-n]
    if n <= 18:
        check_order(kept+moved)
    assert set(kept+moved) == labels


def anti(X):
    n, r = X.n, X.r
    def at(i, sign, t):
        w = [0]*n
        w[i-1], w[-1] = sign, t
        return X.at[tuple(w[k]-w[k+1] for k in range(n-1))+(w[-2]+w[-1],)]
    V = fmpz_mat(X.hdim, r+1)
    for j, (i, sign) in enumerate([(i, 1) for i in range(1, n)]
                                 +[(i, -1) for i in reversed(range(1, n))]):
        a, b = at(i, sign, 1), at(i, sign, -1)
        assert X.h[a] == X.h[b] == n-2+j
        V[a, j] = 1 if sign == 1 else -2
        V[b, j] = -V[a, j]
    assert V.rank() == r+1
    assert sum(1 for w in X.W if w[-2] > w[-1]) == r+1
    C = fmpz_mat(r+1, r+1)
    for j in range(r):
        C[j+1, j] = 1
    assert X.H*V == V*C
    C[0, r-1] = C[1, r] = -2
    assert X.A*V == r*V*C


def spectrum(X):
    n, r = X.n, X.r
    N = r+1
    assert X.dim == 2*r-1 and r == 2*n-3 and X.hdim == r*n+n
    assert X.A.rank() == X.hdim-n
    x = fmpz_poly([0, 1])
    H = X.A/r
    assert X.A == r*H
    poly = H.charpoly()
    assert all(poly[k] == 0 for k in range(poly.degree()) if k < n or (k-n) % r)
    P = fmpz_poly([poly[n+j*r] for j in range(n+1)])
    assert P[0]
    mod = fmpz_poly([int(i % 2 == 0) for i in range(N-1)])
    factor = -4*(1+x)**N % mod
    cols = [factor*x**i % mod for i in range(N-2)]
    B = fmpz_mat([[col[i] for col in cols] for i in range(N-2)])
    assert P**2 == (x+4)**4*B.charpoly()
    mult = 2+int(N % 3 == 0)
    assert not P % ((x+4)**mult)
    assert P.gcd(P.derivative()).degree() == mult-1
    return mult


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    # The predicted b_i have degree at most 2*i. In the cleared recurrence
    # the largest possible degree is 2*(3+1)=8, so nine values suffice.
    for N in range(6, 15):
        cubic(N)
    print('cubic recurrence polynomial identities checked at nine arguments')
    repeats = 0
    for n in range(4, 101):
        labels, extra = windows(n)
        helix(n, labels)
        repeats += extra
    print('windows and helix 4..100, triple groups', repeats, 'BWB through rank 18')
    for n in range(4, 13):
        X = Quotient('D', n, 2)
        anti(X)
        mult = spectrum(X)
        series(X, 10)
        print('D', n, 'rank', X.hdim, 'zero', n, 'spin multiplicity', mult,
              'anti-quadric -1 and scalar J through degree 10')

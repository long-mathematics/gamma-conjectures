"""Classical and quantum divisor on IG(k,2n), with minimal right representatives.

The labels are in the conventions of rank-six/main.tex. No full flag needs
to be constructed. Open intervals in the spectral computations are strict.
"""
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

from flint import fmpz_mat, fmpz_poly

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'anc'))
from flags45 import first, signed_key, inverse


def minimal(n, front):
    used = set(map(abs, front))
    return tuple(sorted(front, key=signed_key)) + tuple(
        j for j in range(1, n + 1) if j not in used)


def labels(n, k):
    for a in combinations(range(1, n + 1), k):
        for signs in product((1, -1), repeat=k):
            yield minimal(n, [s * i for s, i in zip(signs, a)])


class Space:
    def __init__(self, n, k):
        assert 1 <= k <= n
        self.n, self.k = n, k
        self.r = r = 2 * n + 1 - k
        self.hdim = N = 2 ** k * comb(n, k)
        self.dim = F = k * (2*n - k) - k * (k - 1) // 2
        self.words = {w: first(w) for w in labels(n, k)}
        self.W = W = sorted(self.words, key=lambda w: (len(self.words[w]), self.words[w]))
        self.h = h = [len(self.words[w]) for w in W]
        self.at = at = {w: i for i, w in enumerate(W)}
        assert len(at) == N and h[0] == 0 and h[-1] == F
        self.dual = dual = [at[minimal(n, [-x for x in w[:k]])] for w in W]
        self.blocks = blocks = [[i for i, d in enumerate(h) if d % r == j]
                                for j in range(r)]
        self.A = A = fmpz_mat(N, N)
        self.H = H = fmpz_mat(N, N)
        for col, w in enumerate(W):
            for i in range(k):
                for j in range(i, n):
                    for sign in ((-1, 1) if j >= k else (-1,)):
                        y = list(w)
                        y[i], y[j] = sign*w[j], sign*w[i]
                        d = 2 if i < j < k else 1
                        row = at[minimal(n, y[:k])]
                        if h[row] == h[col]+1:
                            H[row, col] += d
                        if h[row] - h[col] in (1, 1-r*d):
                            A[row, col] += d*r
        for i, j in enumerate(dual):
            assert dual[j] == i and h[j] + h[i] == F
            for l in range(N):
                assert A[j, l] == A[dual[l], i] and H[j, l] == H[dual[l], i]
        self.Ar = [fmpz_mat([[A[i, j] for j in b] for i in blocks[(p+1)%r]])
                   for p, b in enumerate(blocks)]

    def profile(self, full=False):
        """Return P,m for det(x-A) = x**m P(x**r), P(0) != 0."""
        r, N = self.r, self.hdim
        p = min(range(r), key=lambda j: len(self.blocks[j]))
        mat = self.Ar[p]
        for j in range(1,r):
            mat = self.Ar[(p+j) % r] * mat
        P = mat.charpoly()
        m = N - r*P.degree()
        while not P[0]:
            P = P.right_shift(1)
            m += r
        if full:
            v = [0]*(N+1)
            v[m::r] = list(P)
            assert self.A.charpoly() == fmpz_poly(v)
        return P, m

    def summary(self, full=False):
        P, m = self.profile(full)
        nullity = self.hdim-sum(a.rank() for a in self.Ar)
        print(self.n, self.k, self.dim, self.hdim, self.r, P.degree(),
              m, nullity, P.gcd(P.derivative()).degree(), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    print('n k dim N r orbits zero nullity excess')
    for arg in sys.argv[1:]:
        n,k = map(int, arg.split(','))
        Space(n,k).summary(full=(n<=7))

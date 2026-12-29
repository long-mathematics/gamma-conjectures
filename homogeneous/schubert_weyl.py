"""Alternative words and direct K-theory localization in the dual Schubert basis."""
from collections import Counter
from functools import cache
from math import prod
from pathlib import Path
import sys

from flint import fmpz_mat, fmpz_poly
from basis import dot, space
from seeds import restore


def localize(X, folder):
    n, f = X.hdim, X.dim
    G, L, _ = restore(X, folder)
    # Opposite lexicographic reduced expressions from the orbit of the weight.
    words = {X.omega: ()}
    for w in X.W[1:]:
        i = max(i for i in X.I if w[i] < 0)
        words[w] = (i,)+words[X.reflect(w, i)]
        assert X.act(words[w], X.omega) == w and len(words[w]) == X.h[X.at[w]]
    changed = sum(words[w] != X.words[w] for w in X.W)

    @cache
    def power(a):
        u = [1]
        for d in range(f+1):
            u.append(u[-1]*(a-d)//(d+1))
        return fmpz_poly(u)

    def mul(a, b):
        return (a*b).truncate(f+1)

    def row(word, sign):
        # Use right-to-left positions. Update all target labels from their
        # possible predecessors, in decreasing length to preserve the old row.
        v = [fmpz_poly() for _ in range(n)]
        v[0] = power(0)
        simple = list(X.torus)
        scan = []
        for i in word:
            height = dot(simple, X.alpha[i])
            assert height > 0
            scan.append((i, height))
            simple[i] -= height
        reached = 0
        for i, b in reversed(scan):
            t = power(sign*b)
            reached += 1
            for j in reversed(range(n)):
                w = X.W[j]
                if X.h[j] > reached or w[i] >= 0:
                    continue
                k = X.at[X.reflect(w, i)]
                v[j] = v[k]+mul(v[j]-v[k], t)
        return v

    whole = Counter(2*sum(a) for a, _ in X.roots)
    den = prod(whole.elements())
    A, B = fmpz_mat(n, n), fmpz_mat(n, n)
    left, right, twist = [], [], []
    for p, w in enumerate(X.W, 1):
        signed = X.tangent(w)
        missing = whole.copy()
        missing.subtract(map(abs, signed))
        assert min(missing.values()) >= 0
        negative = [v for v in signed if v < 0]
        fac = (-1)**len(negative)*power(sum(negative))
        for a in missing.elements():
            fac = mul(fac, fmpz_poly((-power(-a)).coeffs()[1:]))
        t = power(dot(X.torus, w))
        dual = row(words[w], 1)
        raw = [mul(fac, a) for a in row(words[w], -1)]
        plus = [mul(t, a) for a in raw]
        left.extend([[a[j] for a in dual] for j in range(f+1)])
        for v, block in ((raw, right), (plus, twist)):
            block.extend([[a[f-j] for a in v] for j in range(f+1)])
        if p % 24 == 0 or p == n:
            M = fmpz_mat(left).transpose()
            A += M*fmpz_mat(right)
            B += M*fmpz_mat(twist)
            left.clear()
            right.clear()
            twist.clear()
    # Before projecting, Euler has known unit lower * upper factorization.
    assert all(x % den == 0 for x in A.entries()+B.entries())
    A = A/den
    B = B/den
    # Equivalently project by upper elimination and reverse the columns.
    V = fmpz_mat(n, n)
    for i in range(n):
        V[i, i] = 1
    U = A*V
    for i in range(n):
        assert U[i, i] == 1
        for j in range(i+1, n):
            c = U[i, j]
            if c:
                for k in range(n):
                    V[k, j] -= c*V[k, i]
                    U[k, j] -= c*U[k, i]
    assert U == A*V and U.transpose().is_upper_triangular()
    P = fmpz_mat(V.transpose().tolist()[::-1]).transpose()
    assert P.transpose()*A*P == G and P.transpose()*B*P == G*L
    print(X.name, "different words", changed, "Euler and twist agree by K-localization",
          flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for name in sys.argv[2:]:
        localize(space(name), Path(sys.argv[1]))

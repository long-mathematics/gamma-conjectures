"""Exact degree certificates. Run with the repository's Python and SymPy pins."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import sys

import sympy as S

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'marked-paths/checks'))
from flag import chosen, first, desc, inverse, dem, normalized, weyl, data, pairings


def degree(w):
    return sum(j for j, bit in enumerate(desc(inverse(w)), 1) if bit)


def signs(exponent, power):
    if power and not exponent:
        return [-1, 1]
    return [-1 if exponent < 0 else 1]


def leading_terms(w):
    """Levi straightening. A key (a,b,r,s) denotes x^a d^b Schur_(s,r)(u,v)."""
    ld = desc(inverse(w))
    dominant = tuple(sum(ld[i:]) for i in range(len(w)))
    m = sum(dominant)
    short = tuple(-i if abs(i) <= 2 else i for i in inverse(w))
    terms = Counter({dominant: 1})
    for j in reversed(first(short)):
        terms = Counter({a: c for a, c in dem(terms, j).items()
                         if sum(map(abs, a)) == m})
    out = Counter()
    for a, c in terms.items():
        if any(x < 0 for x in a[2:]):
            continue
        z = [x-i for i, x in enumerate(a[2:])]
        if len(set(z)) < len(z):
            continue
        inversions = sum(y > x for i, x in enumerate(z) for y in z[i+1:])
        lam = [x+i for i, x in enumerate(sorted(z, reverse=True))]
        assert all(0 <= i <= 2 for i in lam)
        r, s = lam.count(2), lam.count(2) + lam.count(1)
        out[-a[0], -a[1], r, s] += c * (-1)**(inversions+s+r)
    return out


def symbol(w):
    n = len(w)
    terms = Counter()
    for (a, b, r, s), c in leading_terms(w).items():
        if c:
            for i in range(r, s+1):
                j = s+r-i
                for t in signs(a, i):
                    for u in signs(b, j):
                        terms[a+t*i, b+u*j] += c
    reduced = Counter()
    for (a, b), c in terms.items():
        if abs(b) > n:
            continue
        if abs(b) == n:
            # d^(-n) = -d^n. Use d h_(n-1) = 0 on the positive power.
            for i in range(1, n):
                for t in signs(a, i):
                    reduced[a+t*i, n-i] -= c * (1 if b > 0 else -1)
        elif b == 1-n:
            reduced[a, n-1] -= c
            for i in range(1, n):
                for t in signs(a, i):
                    for u in signs(0, n-1-i):
                        reduced[a+t*i, u*(n-1-i)] -= c
        else:
            reduced[a, b] += c
    out = Counter()
    for (a, b), c in reduced.items():
        if abs(a) <= n:
            out[abs(a) if a == -n else a, b] += -c if a == -n else c
    return {k: v for k, v in out.items() if v}


def norm(t):
    return sum(map(abs, t))


def order(X, f):
    """Select a common flag, requiring centre-out completion on each sign."""
    available = set(range(len(f)))
    remaining = set(available)
    supports = [
        {i for i in available if X[i, j]} for j in range(len(f))]
    completed = set()
    result = []
    while available:
        for j in sorted(remaining):
            candidates = supports[j] & available
            if len(candidates) != 1:
                continue
            i, = candidates
            a, b = f[i]
            if a*b >= 0 and (b, a) in f and (a == b or f.index((b, a)) not in available):
                if abs(a-b) >= 2:
                    s = 1 if a > b else -1
                    if (a-s, b+s) not in completed:
                        continue
                completed.update([(a, b), (b, a)])
            assert abs(X[i, j]) == 1
            result.append((i, j))
            remaining.remove(j)
            available.remove(i)
            break
        else:
            raise AssertionError(('no pivot', f, available))
    p, q = zip(*result)
    assert X[list(p), list(q)].is_upper
    return result


def original(n, labels):
    """Independent full characters and orthogonalization from the older script."""
    F, _, G, _, _ = data(n)
    mon = [t + (0,)*(n-2) for t in F]
    T = (S.Matrix([pairings(n, w, mon) for w in labels])*G.inv()).T
    X = normalized(G.T, T)
    for j, w in enumerate(labels):
        assert all(norm(t) <= degree(w) or not (T[i, j] or X[i, j]) for i, t in enumerate(F))
    return F, T, X


def certify(n, compare=False, verbose=False, witness=None):
    assert n >= 2
    labels = chosen(n)
    F = sorted(((a, b) for a in range(1-n, n+1) for b in range(2-n, n)), key=norm)
    assert len(labels) == len(F) == 4*n*(n-1)
    if compare:
        raw, full_t, full_x = original(n, labels)
    G = S.Matrix([[weyl((a-i, b-j)+(0,)*(n-2)) for a, b in F] for i, j in F])
    digest = sha256()
    largest = 0
    for m in range(2*n):
        V = [w for w in labels if degree(w) == m]
        f = [t for t in F if norm(t) == m]
        r = len(V)
        largest = max(largest, r)
        assert r == len(f)
        B = G[:r, :r]
        cols = [symbol(w) for w in V]
        assert all(set(c) <= set(f) for c in cols)
        T = S.Matrix([[c.get(a, 0) for a in f] for c in cols]).T
        X = normalized(B.T, T)
        if compare:
            I, J = [raw.index(a) for a in f], [labels.index(w) for w in V]
            assert T == full_t[I, J] and X == full_x[I, J]
        for i, j in order(X, f):
            if witness is not None:
                witness.append(f[i])
            line = f'{m} {V[j][:2]} {f[i]} {X[i, j]}'
            digest.update((line+'\n').encode())
            if verbose:
                print(line)
        G = G[r:, r:] - G[r:, :r]*B.inv()*G[:r, r:]
    assert not G.rows
    print(n, len(F), largest, digest.hexdigest(), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ranks', nargs='+', type=int)
    parser.add_argument('--compare', action='store_true')
    parser.add_argument('--verbose', action='store_true')
    args = parser.parse_args()
    for n in args.ranks:
        certify(n, args.compare, args.verbose)

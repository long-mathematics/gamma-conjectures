"""Type C diagnostics in ordinary K modulo a prime. No path integration."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'marked-paths'/'checks'))
from flag import dem, desc, first, full_labels, inverse, weyl

P = 1000003


def dominant(w):
    d = desc(inverse(w))
    return tuple(sum(d[i:]) for i in range(len(w)))


def tail(w):
    return tuple(x if abs(x) < abs(w[0]) else x-(1 if x > 0 else -1)
                 for x in w[1:])


@cache
def character(w, atom=False):
    terms = Counter({dominant(w): 1})
    if atom:
        for j in first(w):
            new = dem(terms, j)
            new.subtract(terms)
            terms = Counter({a: c for a, c in new.items() if c})
        return terms
    for j in reversed(first(tuple(-a for a in inverse(w)))):
        terms = dem(terms, j)
    return {tuple(-a for a in y): c for y, c in terms.items()}


def solve(A, B):
    M = np.hstack([A, B]) % P
    for i in range(len(A)):
        j = next(j for j in range(i, len(A)) if M[j, i])
        M[[i, j]] = M[[j, i]]
        M[i] = M[i] * pow(int(M[i, i]), -1, P) % P
        idx = np.flatnonzero(M[:, i])
        idx = idx[idx != i]
        M[idx] = (M[idx] - M[idx, i, None]*M[i, :]) % P
    assert np.array_equal(M[:, :len(A)], np.eye(len(A)))
    return M[:, len(A):]


def normalize(T, H):
    X = T.copy()
    G = (T.T @ H % P) @ T % P
    for i in range(len(G)):
        assert G[i, i] == 1
        u = G[i, i+1:].copy()
        X[:, i+1:] = (X[:, i+1:] - X[:, i, None]*u) % P
        G[i+1:, i+1:] = (G[i+1:, i+1:] - G[i+1:, i, None]*u) % P
    check_lower((X.T @ H % P) @ X % P)
    return X


def check_lower(G):
    assert np.all(np.diag(G) == 1) and not np.any(np.triu(G, 1))


def peel(B):
    assert B.shape[0] == B.shape[1]
    solve(B, np.eye(len(B), dtype=np.int64))
    start = len(B)
    while len(B):
        single = np.flatnonzero(np.count_nonzero(B, axis=0) == 1)
        if not len(single):
            break
        j = single[0]
        i, = np.flatnonzero(B[:, j])
        B = np.delete(np.delete(B, i, axis=0), j, axis=1)
    return start-len(B)


def run(n):
    W = list(full_labels(n))
    U = full_labels(n-1)
    window = list(range(1-n, n+1))
    raw = [a[::-1] for a in product(*(range(1-i, i+1) for i in range(1, n+1)))]

    def pairings(columns):
        return np.array([[sum(c*weyl(tuple(y-x for x, y in zip(a, b)))
                              for b, c in terms.items()) % P for terms in columns]
                         for a in raw], dtype=np.int64)

    H = pairings([{a: 1} for a in raw])
    check_lower(H.T)
    T = solve(H, pairings([character(w) for w in W]))
    paired_Q = pairings([character(w, True) for w in W])
    cross = T.T @ paired_Q % P
    perm = sorted(range(len(W)), key=lambda j: U[tail(W[j])])
    check_lower(cross)
    check_lower(cross[np.ix_(perm, perm)])
    X = normalize(T, H)
    V = normalize(T[:, perm], H)
    # Use T^L, not a nonequivariant specialization of V^L over the base.
    relative = pairings([{(k,)+a: c for a, c in character(u).items()}
                         for u in U for k in window])
    C = solve(relative, H @ V % P)
    d = 2*n
    for u, i in U.items():
        J = slice(i*d, (i+1)*d)
        assert not np.any(C[J.stop:, J])
        g = C[J, J]
        check_lower((g.T @ H[:d, :d] % P) @ g % P)
        deg = [sum(dominant(W[j]))-sum(dominant(u)) for j in perm[J]]
        assert sorted(deg) == sorted(map(abs, window))
        for j, m in enumerate(deg):
            assert all(abs(k) <= m or not g[r, j] for r, k in enumerate(window))
        for m in range(n+1):
            rows = [r for r, k in enumerate(window) if abs(k) == m]
            cols = [j for j, h in enumerate(deg) if h == m]
            block = g[np.ix_(rows, cols)]
            # Reverse enumeration for the exceptional order. Pick its first tie.
            unit, = np.flatnonzero(block[:, -1])
            assert block[unit, -1] in (1, P-1)
            assert peel(block) == len(rows)
    for k in range(1, n):
        # The projection kernel is detected by pairing with every retained line.
        rows = [i for i, f in enumerate(raw) if not any(f[k:])]
        J = [j for j, w in enumerate(W) if not any(desc(w)[k:])]
        other = sorted(set(range(len(W)))-set(J))
        outside = sorted(set(range(len(raw)))-set(rows))
        assert len(J) == len(rows)
        assert not np.any(paired_Q[np.ix_(rows, other)])
        assert not np.any(T[np.ix_(outside, J)])
        assert not np.any(X[np.ix_(outside, J)])
        Hk = H[np.ix_(rows, rows)]
        Xk = normalize(T[np.ix_(rows, J)], Hk)
        assert np.array_equal(Xk, X[np.ix_(rows, J)])
        groups = [i for u, i in U.items() if not any(desc(u)[k-1:])]
        slots = [i*d+j for i in groups for j in range(d)]
        assert sorted(perm[i] for i in slots) == J
        Vk = normalize(T[np.ix_(rows, [perm[i] for i in slots])], Hk)
        Ck = solve(relative[np.ix_(rows, slots)], Hk @ Vk % P)
        for b, i in enumerate(groups):
            sub = slice(b*d, (b+1)*d)
            parent = slice(i*d, (i+1)*d)
            assert not np.any(Ck[sub.stop:, sub])
            assert np.array_equal(Ck[sub, sub], C[parent, parent])
        print(f'C{n}  consecutive length {k}  labels {len(J)}  blocks {len(groups)}')
    r = [i for i, f in enumerate(raw) if sum(map(abs, f)) == 3]
    c = [i for i, w in enumerate(W) if sum(dominant(w)) == 3]
    count = peel(X[np.ix_(r, c)])
    print(f'C{n}  labels {len(W)}  projective blocks {len(U)}  '
          f'direct degree-three peeling {count}/{len(r)}')
    if n == 4:
        assert (count, len(r)) == (39, 48)


if __name__ == '__main__':
    assert np.iinfo(np.int64).max > 384*(P-1)**2
    for rank in (2, 3, 4):
        run(rank)

"""Certified Gamma indices and signed mutations on the type C4 maximal quotients."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import factorial
from pathlib import Path
import json
import sys

import sympy as S
from flint import acb, arb, acb_mat, acb_poly, acb_series, ctx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "complete-deformation"))
from check import character, desc, first, full_labels
from flag import weyl, right, normalized


def select(k):
    global K, W, h, N, F, half, index, H, J, A, T, I
    K = k
    W = [
        w
        for w in full_labels(4)
        if all(i == k or not d for i, d in enumerate(desc(w), 1))
    ]
    h = [len(first(w)) for w in W]
    N = len(W)
    F = max(h)
    half = F // 2
    index = 9 - k
    assert (k, N, F) in [(3, 32, 12), (4, 16, 10)]
    assert W == sorted(W, key=lambda w: (len(first(w)), first(w)))
    H = S.zeros(N)
    A = S.zeros(N)

    def minimal(y):
        return tuple(sorted(y[:k], key=lambda i: (i < 0, i))) + tuple(
            abs(x) for x in y[k:]
        )

    J = S.eye(N)[[W.index(minimal([-x for x in w])) for w in W], :]
    for c, w in enumerate(W):
        for i in range(k):
            for j in range(i, 4):
                for sign in [1, -1] if j > i else [-1]:
                    b = list(w)
                    b[i], b[j] = sign * w[j], sign * w[i]
                    d = 1 if i == j or j >= k else 1 - sign
                    if not d:
                        continue
                    r = W.index(minimal(b))
                    if h[r] == h[c] + 1:
                        H[r, c] += d
                    if h[r] in (h[c] + 1, h[c] + 1 - index * d):
                        A[r, c] += index * d
    assert (J * A).is_symmetric() and (J * H).is_symmetric()
    T = [character(w) for w in W]
    gram.cache_clear()
    I = ball(S.eye(N))


@cache
def gram():
    def pair(x, y):
        return sum(
            a * b * weyl(tuple(j - i for i, j in zip(u, v)))
            for u, a in x.items()
            for v, b in y.items()
        )

    return S.Matrix([[pair(x, y) for y in T] for x in T])


def svk():
    G = gram()
    X = normalized(G.T, S.eye(N))[:, ::-1]
    return X, X.T * G * X


def ball(M):
    assert all(x.is_Integer for x in M)
    return acb_mat([[int(v) for v in row] for row in M.tolist()])


def diag(v):
    d = acb_mat(len(v), len(v))
    for j, x in enumerate(v):
        d[j, j] = x
    return d


def diff(w):
    D = {(1, 2, 3, 4): Fraction(1)}
    for i in first(w):
        E = Counter()
        for a, c in D.items():
            d = a[i] - a[i + 1] if i < 3 else 2 * a[i]
            E[a] += c / d
            E[right(a, i)] -= c / d
        D = E
    return D


def gamma():
    z = [arb(0), -arb.const_euler()] + [
        (-1) ** k * arb(k).zeta() / k for k in range(2, F + 1)
    ]
    pi = arb.pi()

    @cache
    def power(a):
        l = [x + y for i, x in enumerate(a[:K]) for y in a[i:K]] + [
            x + y for x in a[:K] for b in a[K:] for y in (b, -b)
        ]
        g = [arb(1)]
        log = [z[k] * k * sum(x**k for x in l) for k in range(F + 1)]
        for k in range(1, F + 1):
            g.append(sum(g[k - j] * log[j] for j in range(1, k + 1)) / k)
        return g

    @cache
    def wt(a):
        return [Counter_sum(a, t) for t in T]

    def Counter_sum(a, t):
        r = Counter()
        for v, c in t.items():
            r[sum(x * y for x, y in zip(a, v))] += c
        return r

    @cache
    def exp(k, v):
        return (acb(0, 2 * pi) * v) ** k / factorial(k)

    def row(w):
        out = [acb(0)] * N
        m = len(first(w))
        for a, c in diff(w).items():
            g = power(a)

            @cache
            def one(v):
                return sum(exp(k, v) * g[m - k] for k in range(m + 1))

            scale = arb(c.numerator) / c.denominator
            for j, t in enumerate(wt(a)):
                out[j] += scale * sum(b * one(v) for v, b in t.items())
        return [x / (2 * pi) ** half for x in out]

    return acb_mat([row(w) for w in W])


def maxabs(M):
    return max(x.abs_upper() for x in M.entries())


def inflate(M, r):
    e = arb(0, r)
    return acb_mat(M.nrows(), M.ncols(), [x + acb(e, e) for x in M.entries()])


def infinity(z, terms):
    """Dual Laplace matrix. U[j] includes the inverse power at z, log degree j."""
    # z on the outgoing ray, principal log
    R = ball(index * H)
    L = z.log() - acb(0, arb.pi())
    Rpow = [I]
    for k in range(F):
        Rpow.append(Rpow[-1] * R)
    B = ball(A)
    U = [acb_mat(N, N) for j in range(F + 1)]
    p = acb_mat(N, N)
    assert A.norm(S.oo) <= 30 and abs(z) > 127
    for m in range(terms + 1):
        V = [acb_mat(N, N) for j in range(F + 2)]
        if m <= F:
            f = (
                acb_series([m + 1, -1], prec=13).gamma()
                * acb_series([0, L], prec=13).exp()
            )
            fac = (-1) ** (m + half) / z ** (m + 1)
        for j in range(F, -1, -1):
            X = B * (
                (U[j + 1] * (j + 1) if j < F else acb_mat(N, N)) - U[j] * m
            ) / z - V[j + 1] * (j + 1)
            for i, d in enumerate(h):
                if d == m:
                    for k in range(N):
                        if h[k] + j <= m:
                            V[j][i, k] = (
                                fac
                                * f[m - h[k] - j]
                                * Rpow[m - h[k]][i, k]
                                / factorial(j)
                            )
                elif d < m and (m - d) % index == 0:
                    for k in range(N):
                        V[j][i, k] = X[i, k] / (d - m)
        U = V[: F + 1]
        p += U[0]
    assert terms > 63
    # m >= 64, contraction factor (m+12)*30/((m-24)*127)<1/2
    rad = max(maxabs(x) for x in U)
    p = inflate(p, rad)
    return p


def spectral():
    """Idempotents, with an auxiliary orthogonal basis of the double eigenspace."""
    nc = 2 if K == 3 else 1
    assert A.rank() == N - nc and A.charpoly().all_coeffs()[-nc:] == [0] * nc
    roots = acb_poly([int(v) for v in A.charpoly().all_coeffs()[:-nc][::-1]]).roots(
        tol=arb(2) ** (-ctx.prec + 40), maxprec=ctx.prec * 3
    )
    rot = acb(0, arb(4073) / 10000).exp()
    U = sorted(roots + [acb(0)], key=lambda x: -float((x * rot).real))
    assert len(roots) == N - nc and all(abs(x) < 18 for x in roots)
    assert all(((x - y) * rot).real > arb("0.001") for x, y in zip(U, U[1:]))
    assert K == 4 or U[15] == 0
    if K == 3:
        U.insert(16, acb(0))
    B = ball(A)
    J0 = ball(J)
    cols = []
    for i, u in enumerate(U):
        if u == 0:
            x = ball(A.nullspace()[i - 15 if K == 3 else 0])
        else:
            # project onto simple eigenline
            x = ball(S.eye(N)[:, 0])
            for k, v in enumerate(U):
                if k != i:
                    x = (B * x - x * v) / (u - v)
        norm = (x.transpose() * J0 * x)[0, 0]
        x = x / (acb(0, 1) * (-norm).sqrt() if norm.real < 0 else norm.sqrt())
        cols.append(x.entries())
    V = acb_mat(cols).transpose()
    assert (V.transpose() * J0 * V).contains(I)
    C = V.transpose() * J0 * ball(S.diag(*[d - half for d in h])) * V
    for i in range(N):
        for j in range(N):
            if i == j or K == 3 and i in [15, 16] and j in [15, 16]:
                assert C[i, j].contains(0)
                C[i, j] = 0
    assert all(sum(abs(x) for x in row) < 20 for row in C.tolist())
    return U, V, C, acb(0, -1) / rot


def propagate(i, U, C, d, steps):
    """Transport the integrated column along two straight segments."""
    v = acb_mat(N, 1)
    v[i, 0] = 1
    z = U[i]
    count = 0
    point = z + 80 * d
    for end in [point, 128 * d]:
        while True:
            first_step = count == 0
            dist = min(
                float(abs(z - u))
                for j, u in enumerate(U)
                if not first_step
                or not (j == i or (K == 3 and j in (15, 16) and i in (15, 16)))
            )
            step = end - z
            last = abs(complex(step)) <= dist * 0.36
            if not last:
                f = dist * 0.36 / abs(complex(step))
                assert 0 < f < 1
                step *= f
            else:
                step = end - z
            q = [
                step / (z - u)
                if not first_step
                or not (j == i or (K == 3 and j in (15, 16) and i in (15, 16)))
                else acb(0)
                for j, u in enumerate(U)
            ]
            assert all(abs(x) < arb("0.37") for x in q)
            count += 1
            X = v
            W = v
            for k in range(1, steps + 1):
                m = k + half * first_step
                b = X * (half + 1 - m) - C * X
                X = acb_mat(N, 1, [a * y / m for a, y in zip(q, b.entries())])
                if first_step:
                    for r in [15, 16] if K == 3 and i in [15, 16] else [i]:
                        X[r, 0] = -sum(C[r, j] * X[j, 0] for j in range(N)) / k
                W = W + X
            # Subsequent Taylor coefficients contract by less than 1/2.
            W = inflate(W, maxabs(X))
            if first_step:
                W = W * (step**half / factorial(half))
            v = W
            if last:
                z = end
                break
            z += step
    return v, count


def selection(order):
    labels = list(range(len(order)))
    word = []
    for target, label in enumerate(order):
        j = labels.index(label)
        while j > target:
            labels[j], labels[j - 1] = labels[j - 1], labels[j]
            word.append(j)
            j -= 1
    assert labels == list(order)
    return word


def replay(G, word):
    X = S.eye(G.rows)
    for signed in word:
        j = abs(signed)
        u, v = X[:, j - 1], X[:, j]
        c = (u.T * G * v)[0]
        if signed > 0:
            X[:, j - 1], X[:, j] = v, u - c * v
        else:
            X[:, j - 1], X[:, j] = v - c * u, u
    return X


def compare(M, G):
    from flag import triangular

    n = M.rows
    E = M.T * G * M
    assert E.is_upper and all(x == 1 for x in E.diagonal())
    assert abs(M.det()) == 1
    rows, cols = triangular(M)
    assert len(rows) == n and M[rows, cols].is_upper
    assert all(abs(x) == 1 for x in M[rows, cols].diagonal())
    a = selection(rows)
    b = selection(cols)
    word = a + [-j for j in reversed(b)]
    L = replay(G, word)
    for j in range(n):
        assert L[:, j] in (M[:, j], -M[:, j])
    print("reference order", *(x + 1 for x in rows))
    print("analytic order", *(x + 1 for x in cols))
    print(
        "signed mutations",
        len(word),
        "nonzeros",
        sum(x != 0 for x in M),
        "largest",
        max(map(abs, M)),
    )
    return word


def certify(k):
    select(k)
    print(f"IG({k},8), {N} columns", flush=True)
    if K == 3:
        Y = S.Matrix.hstack(*A.nullspace())
        assert Y.T * J * Y == -6 * S.eye(2)
        assert Y.T * J * S.eye(N)[:, 0] == S.Matrix([0, 1])
        for i in range(2):
            assert all(h[j] % 6 == (3 if i == 0 else 0) for j in range(N) if Y[j, i])
    U, V, C, d = spectral()
    X, G = svk()
    g = gamma() * ball(X)
    halfturn = (
        diag([(-1) ** (j - half) for j in h])
        * (-acb(0, arb.pi()) * ball(index * H)).exp()
    )
    err = (halfturn * g).transpose() * ball(J) * g - ball(G)
    assert err.contains(acb_mat(N, N)) and maxabs(err) < arb("1e-70")
    z = 128 * d
    p = infinity(z, 85)
    L = ball(G.inv()) * (p * g).transpose() * ball(J) * (I * z - ball(A)) * V
    D = []
    for i in range(N):
        b, _ = propagate(i, U, C, d, 215)
        D.append(L * b)
    if K == 3:
        x, y = D[15], D[16]
        D[15], D[16] = (x + y) / arb(2).sqrt(), (x - y) / arb(2).sqrt()
    columns = []
    for c in D:
        col = []
        for y in c.entries():
            v = y.unique_fmpz()
            assert v is not None and abs(y - v) < arb("1e-12")
            col.append(int(v))
        if next(x for x in col if x) < 0:
            col = [-x for x in col]
        columns.append(col)
    # The coincident orthogonal lines can be interchanged.
    if K == 3:
        columns[15:17] = sorted(columns[15:17])
    M = S.Matrix(columns).T
    if K == 3:
        assert (M.T * G * M)[15, 16] == 0
    word = compare(M, G)
    return dict(columns=columns, word=word)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ctx.prec = 480
    ctx.cap = 13
    for k in (3, 4):
        obj = certify(k)
        dest = Path(__file__).with_name(f"ig{k}.json")
        if sys.argv[1:] == ["--generate"]:
            dest.write_text(json.dumps(obj) + "\n")
        else:
            assert obj == json.loads(dest.read_text())
        print("Every coordinate within 1e-12. Exact replay passed.", flush=True)

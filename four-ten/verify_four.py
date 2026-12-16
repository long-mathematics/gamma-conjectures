"""Certified Gamma indices and signed mutations on the isotropic Grassmannian IG(4,10) and LG(5,10)."""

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
from flag import weyl, right, normalized, triangular, dem
import numpy as np
import multiprocessing
import argparse


def select(k):
    global K, W, h, N, F, b0, index, H, J, A, T, I
    K = k
    W = [
        w
        for w in full_labels(5)
        if all(i == k or not d for i, d in enumerate(desc(w), 1))
    ]
    h = [len(first(w)) for w in W]
    N = len(W)
    F = max(h)
    b0 = (F + 1) // 2
    index = 11 - k
    assert (k, N, F) in ((4, 80, 18), (5, 32, 15))
    assert W == sorted(W, key=lambda w: (len(first(w)), first(w)))
    H = S.zeros(N)
    A = S.zeros(N)

    def minimal(y):
        return tuple(sorted(y[:k], key=lambda i: (i < 0, i))) + tuple(
            sorted(abs(x) for x in y[k:])
        )

    J = S.eye(N)[[W.index(minimal([-x for x in w])) for w in W], :]
    for c, w in enumerate(W):
        for i in range(k):
            for j in range(i, 5):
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

    I = ball(S.eye(N))


def ball(M):
    assert all(x.is_Integer for x in M)
    return acb_mat([[int(v) for v in row] for row in M.tolist()])


def diag(v):
    d = acb_mat(len(v), len(v))
    for j, x in enumerate(v):
        d[j, j] = x
    return d


def maxabs(M):
    return max(x.abs_upper() for x in M.entries())


def inflate(M, r):
    e = arb(0, r)
    return acb_mat(M.nrows(), M.ncols(), [x + acb(e, e) for x in M.entries()])


def spectral():
    """The last N - r*l columns are an arbitrary rational basis of ker A."""
    l, nullity = (11, 3) if K == 4 else (5, 2)
    assert A.norm(S.oo) <= 42
    poly = (A / index).charpoly().as_poly()
    assert poly.gcd(poly.diff()).degree() == nullity - 1 and poly.nth(nullity) != 0
    roots = acb_poly([int(v) for v in poly.all_coeffs()[::-1]][nullity:]).roots(
        tol=arb(2) ** (-ctx.prec + 30), maxprec=ctx.prec * 3
    )
    roots = [u * index for u in roots]
    assert len(roots) == N - nullity and all(abs(v) < 25 for v in roots)
    theta = arb(1549) / 5000 if K == 4 else arb(1237) / 10000
    d = direction(theta)
    U0 = sorted(
        [
            v
            for v in roots
            if abs(v.arg()) < arb("0.5") and (K == 5 or v.arg() > arb("-0.1"))
        ],
        key=lambda u: -float((u / d).imag),
    )
    assert len(U0) == l
    if K == 4:
        assert all(abs(v.arg() - arb.pi() / 7) < arb("0.001") for v in U0[:3])
        assert all(abs(v.arg()) < arb("0.066") for v in U0[3:])
    else:
        assert all(abs(v.arg()) < arb("0.262") for v in U0)
    omega = direction(-2 * arb.pi() / index)
    U = [u * omega**j for j in range(index) for u in U0] + [acb(0)]
    assert all(
        abs(((u - v) / d).imag) > arb("0.032") for i, u in enumerate(U) for v in U[:i]
    )
    B = ball(A)
    J0 = ball(J)
    cols = []
    for i, u in enumerate(U0):
        x = ball(S.eye(N)[:, 0])
        for k, v in enumerate(U):
            if k != i:
                x = (B * x - x * v) / (u - v)
        norm = (x.transpose() * J0 * x)[0, 0]
        assert abs(norm) > 0
        x = x / (acb(0, 1) * (-norm).sqrt() if norm.real < 0 else norm.sqrt())
        cols.append(x.entries())
    kernel = S.Matrix.hstack(
        *(x * S.ilcm(*(int(z.q) for z in x)) for x in A.nullspace())
    )
    assert kernel.cols == nullity
    V = acb_mat(
        [
            [
                x * direction(arb.pi() * j * (2 * h[i] - F) / index)
                for i, x in enumerate(col)
            ]
            for j in range(index)
            for col in cols
        ]
        + [ball(x).entries() for x in kernel.columnspace()]
    ).transpose()
    U += [acb(0)] * (nullity - 1)
    D = S.eye(N)
    D[-nullity:, -nullity:] = kernel.T * J * kernel
    assert (V.transpose() * J0 * V).contains(ball(D))
    C = (
        ball(D).inv()
        * V.transpose()
        * J0
        * ball(S.diag(*[2 * d - F for d in h]))
        * V
        / 2
    )
    for i in range(N - nullity):
        assert C[i, i].contains(0)
        C[i, i] = 0
    assert (B * V - V * diag(U)).contains(acb_mat(N, N))
    assert all(sum(abs(x) for x in row) < 60 for row in C.tolist())
    return U, V, C, d


def direction(theta):
    return acb(0, theta).exp()


def propagate(i, U, C, d, steps):
    """Transport the integrated column along two straight segments."""
    v = acb_mat(N, 1)
    v[i, 0] = 1
    z = U[i]
    count = 0
    point = z + 80 * d
    for end in [point, 256 * d]:
        while True:
            first_step = count == 0
            dist = min(
                float(abs(z - u)) for j, u in enumerate(U) if not first_step or j != i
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
                step / (z - u) if not first_step or j != i else acb(0)
                for j, u in enumerate(U)
            ]
            assert all(abs(x) < arb("0.37") for x in q)
            count += 1
            X = v
            W = v
            for k in range(1, steps + 1):
                m = k + b0 * first_step
                b = X * (b0 + 1 - m) - C * X
                X = acb_mat(N, 1, [a * y / m for a, y in zip(q, b.entries())])
                if first_step:
                    X[i, 0] = -sum(C[i, j] * X[j, 0] for j in range(N)) / k
                W = W + X
            # Subsequent Taylor coefficients contract by less than 1/2.
            W = inflate(W, maxabs(X))
            if first_step:
                W = W * (step**b0 / factorial(b0))
            v = W
            if last:
                z = end
                break
            z += step
    return v, count


def pack(x):
    pair = (x.real.str(220), x.imag.str(220))
    assert acb(*pair).contains(x)
    return pair


def levi(x):
    return tuple(sorted(x[:K])) + tuple(sorted(map(abs, x[K:])))


def data():
    for t in T:
        for i in (0, 1, 2, 4 if K == 4 else 3):
            assert dem(t, i) == t
    mon = sorted({x for t in T for x in t})
    reps = sorted(
        {
            x
            for x in mon
            if x[0] >= x[1] >= x[2] >= x[3] and (x[4] >= 0 if K == 4 else x[3] >= x[4])
        }
    )

    def decompose(t):
        rem = Counter(t)
        coeff = Counter()
        for x in sorted(reps, reverse=True):
            if not rem[x]:
                continue
            coeff[x] = rem[x]
            irr = {x: 1}
            for j in [0, 1, 0, 2, 1, 0] + ([4] if K == 4 else [3, 2, 1, 0]):
                irr = dem(irr, j)
            rem.subtract({z: coeff[x] * c for z, c in irr.items()})
        assert not any(rem.values())
        return coeff

    a = np.array([[t.get(x, 0) for x in mon] for t in T], dtype=np.int64)
    sums = []
    for t in T:
        y = decompose(t)
        sums.append([y[x] for x in reps])
    b = np.array(sums, dtype=np.int64).T
    assert (
        sum(abs(int(z)) for z in a.flat) < 10**6
        and sum(abs(int(z)) for z in b.flat) < 10**6
    )
    assert (np.abs(b).sum(axis=0) <= np.abs(a).sum(axis=1)).all()

    def gram(t):
        C = np.array(
            [
                [
                    weyl(
                        (
                            u - i + t,
                            v - j + t,
                            w - k + t,
                            x - l + t,
                            y - m + (t if K == 5 else 0),
                        )
                    )
                    for u, v, w, x, y in reps
                ]
                for i, j, k, l, m in mon
            ],
            dtype=np.int64,
        )
        bound = (
            max(abs(int(C.min())), abs(int(C.max())))
            * int(np.max(np.abs(a).sum(axis=1))) ** 2
        )

        assert bound < 2**63
        return S.Matrix((a @ C @ b).tolist())

    H0 = gram(0)
    X = normalized(H0.T, S.eye(N))[:, ::-1]
    G = X.T * H0 * X
    L = G.inv() * X.T * gram(1) * X
    assert L.T * G * L == G
    return X, G, L


def diff(w):
    D = {(1, 2, 3, 4, 5): Fraction(1)}
    for i in first(w):
        E = Counter()
        for a, c in D.items():
            d = a[i] - a[i + 1] if i < 4 else 2 * a[i]
            E[a] += c / d
            E[right(a, i)] -= c / d
        D = E
    reduced = Counter()
    for a, c in D.items():
        reduced[levi(a)] += c
    return reduced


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
        return [x / (2 * pi) ** (arb(F) / 2) for x in out]

    return acb_mat([row(w) for w in W])


def infinity(z):
    R = ball(index * H)
    B = ball(A)
    L = z.log() - acb(0, arb.pi())
    Rpow = [I]
    for _ in range(F):
        Rpow.append(Rpow[-1] * R)
    assert A.norm(S.oo) <= 42 and (index * H).norm(1) <= 42 and abs(z) > 255
    prev = acb_mat(N, N)
    total = acb_mat(N, N)
    delta = arb(2 * b0 - F) / 2
    for m in range(121):
        src = B * (prev * R - prev * (m + delta)) / z
        cur = acb_mat(N, N)
        if m <= F:
            f = (
                acb_series([m + 1 + delta, -1], prec=19).gamma()
                * acb_series([0, L], prec=19).exp()
            )
            fac = direction(arb.pi() * (2 * m - F) / 2) / z ** (m + 1 + delta)
            for i, d in enumerate(h):
                if m == d:
                    for j, e in enumerate(h):
                        if e <= m:
                            cur[i, j] = fac * f[m - e] * Rpow[m - e][i, j]
        for d in range(m % index, min(m, F + 1), index):
            idx = [i for i in range(N) if h[i] == d]
            if not idx:
                continue
            y = acb_mat([[src[i, j] for j in range(N)] for i in idx]) / (d - m)
            x = y
            for _ in range(F):
                y = y * R / (m - d)
                x = x + y
            for i, row in zip(idx, x.tolist()):
                for j, e in enumerate(row):
                    cur[i, j] = e
        total += cur
        prev = cur
    err = maxabs(prev)
    assert err < arb("1e-100")
    return inflate(total, err)


def indices(g, G, d, packed):
    """Use the finite endpoint pairing, followed by the integrality input."""
    z = 256 * d
    p = infinity(z)
    b = acb_mat([[acb(*x) for x in col] for col in packed]).transpose()
    values = ball(G.inv()) * (p * g).transpose() * ball(J) * (I * z - ball(A)) * b
    cols = []
    for row in values.transpose().tolist():
        col = []
        for x in row:
            n = x.unique_fmpz()
            assert n is not None and abs(x - n) < arb("1e-16"), x
            col.append(int(n))
        if next(n for n in col if n) < 0:
            col = [-n for n in col]
        cols.append(col)
    return S.Matrix(cols).T


def word(start, end, sign, offset=0):
    """Reduced adjacent sort, one-based. Positive signs denote right mutations."""
    a = list(start)
    steps = []
    for j, v in enumerate(end):
        i = a.index(v)
        while i > j:
            a[i - 1], a[i] = a[i], a[i - 1]
            steps.append(sign * (i + offset))
            i -= 1
    assert a == list(end)
    return steps


def replay(G, M, steps):
    """Use Python integers for both mutable columns and their Euler images."""
    B = np.array(M, dtype=object)
    P = np.array(G, dtype=object) @ B
    for x in steps:
        j = abs(x)
        assert 1 <= j < M.cols
        m = B[:, j - 1] @ P[:, j]
        for Y in (B, P):
            y, z = Y[:, j - 1], Y[:, j]
            if x > 0:
                Y[:, j - 1], Y[:, j] = z.copy(), y - m * z
            else:
                Y[:, j - 1], Y[:, j] = z - m * y, y.copy()
    return S.Matrix(B.tolist())


def exceptional(G, M):
    E = M.T * G * M
    assert E.is_upper and all(x == 1 for x in E.diagonal())
    assert abs(M.det()) == 1


def compare(G, M):
    rows, cols = triangular(M)
    assert len(rows) == N and M[rows, cols].is_upper
    assert all(abs(x) == 1 for x in M[rows, cols].diagonal())
    s = word(range(N), rows, 1)
    t = word(range(N), cols, 1)
    path = s + [-j for j in reversed(t)]
    X = replay(G, S.eye(N), path)
    for j in range(N):
        assert X[:, j] in (M[:, j], -M[:, j])
    print("pivots", len(rows), "right", len(s), "left", len(t), "total", len(path))
    return path


def intlist(M):
    return [[int(x) for x in v] for v in M.T.tolist()]


def send(i):
    x, count = propagate(i, U, C, d, 260)
    return [pack(y) for y in (V * x).entries()]


def pool_map(jobs, workers):
    if workers > 1:
        with multiprocessing.get_context("fork").Pool(min(workers, len(jobs))) as pool:
            return pool.map(send, jobs)
    return list(map(send, jobs))


def sectors(k, workers):
    global U, V, C, d, frame
    ctx.prec = 680
    ctx.cap = 19
    select(k)
    U, V, C, d = spectral()
    X, G, L = data()
    g = gamma() * ball(X)
    frame = g
    turn = (
        diag([direction(arb.pi() * (2 * j - F) / 2) for j in h])
        * (-acb(0, arb.pi()) * ball(index * H)).exp()
    )
    err = (turn * g).transpose() * ball(J) * g - ball(G)
    assert err.contains(acb_mat(N, N)) and maxabs(err) < arb("1e-100")
    print("k", K, "rank", N, "index", index, "Euler and half-turn verified", flush=True)
    jobs = range(11 if k == 4 else 5)
    rays = pool_map(jobs, workers)
    D = indices(g, G, d, rays)
    print(
        "sector", D.cols, "columns", len(D.todok()), "nonzero coordinates", flush=True
    )
    return G, L, D


def exterior(U, G, L, D):
    """Rotate disjoint angular groups inward, never sweeping through zero."""
    if K == 4:
        phi = arb(1549) / 5000
        start, stop = 7, -6
        scale = arb.pi() / 7
        gap = arb("0.10")
        base = 3
    else:
        phi = -arb(56) / 125
        start, stop = 2, -3
        scale = arb.pi() / 3
        gap = arb("0.32")
        base = 2
    r = D.cols
    n = index * r

    def order(S0, phase):
        d = direction(phase)
        h = {i: (U[(i - base * r) % n] / d).imag for i in S0}
        result = sorted(S0, key=lambda i: -float(h[i]))
        assert all(h[i] > h[j] for i, j in zip(result, result[1:]))
        if len(result) == n:
            assert all(abs(t) > arb("0.032") for t in h.values())
            assert all(h[i] - h[j] > arb("0.032") for i, j in zip(result, result[1:]))
        return result

    mtx = [L ** (-base) * D]
    for i in range(index - 1):
        mtx.append(L * mtx[-1])
    M = S.Matrix.hstack(*mtx)
    path = []
    groups = {}
    eta = {}
    split = 1 if K == 4 else 0
    for m in range(start, stop - 1, -1):
        if K == 4:
            a = 11 * (3 - m // 2)
            old = list(range(a, a + 3) if m % 2 else range(a + 3, a + 11))
            sign = -1 if m % 2 else 1
        else:
            old = list(range(5 * (2 - m), 5 * (3 - m)))
            sign = -1 if m >= 0 else 1
        eta[m] = m * scale + (1 if m >= split else -1) * gap
        groups[m] = order(old, eta[m])
        path += word(old, groups[m], sign, old[0])
    upper = []
    for m in range(start, split - 1, -1):
        act = upper + groups[m]
        assert act == order(act, eta[m])
        upper = order(act, eta[m - 1] if m > split else phi)
        path += word(act, upper, 1)
    lower = []
    for m in range(stop, split):
        act = groups[m] + lower
        assert act == order(act, eta[m])
        lower = order(act, eta[m + 1] if m < split - 1 else phi)
        path += word(act, lower, -1, n - len(lower))
    labels = upper + lower
    assert labels == order(list(range(n)), phi)
    print("sweep", len(upper), len(lower), len(path))
    Q = replay(G, M, path)
    assert (Q.T * G * Q).is_upper and all(v == 1 for v in (Q.T * G * Q).diagonal())
    return Q, path, len(upper), labels


def project(G, Q, r):
    A = Q[:, :r]
    B = Q[:, r:]
    P = (
        S.eye(N)
        - A * (A.T * G.T * A).inv() * A.T * G.T
        - B * (B.T * G * B).inv() * B.T * G
    )
    assert P * P == P
    return P


def finish(G, Q, r):
    P = project(G, Q, r)
    E = S.eye(N)
    if K == 4:
        assert r == 36
        F = P[:, [34, 40, 41]]
        assert F == S.Matrix.hstack(E[:, 34] - E[:, 36], E[:, 40], E[:, 41])
        F = F * S.Matrix([[0, 1, 0], [1, -1, 0], [0, 0, 1]])
        assert F.T * G * F == S.Matrix([[1, -1, 0], [0, 1, 1], [0, 0, 1]])
    else:
        assert r == 15
        F = P[:, [14, 19]]
        assert F == S.Matrix.hstack(
            E[:, 14] - 10 * E[:, 16] - 110 * E[:, 24] + 44 * E[:, 26] - 836 * E[:, 31],
            E[:, 19] - 132 * E[:, 31],
        )
        assert F.T * G * F == S.eye(2)
    Y = S.Matrix.hstack(Q[:, :r], F, Q[:, r:])
    exceptional(G, Y)
    assert (P * F == F) and (P * Q == S.zeros(N, Q.cols))
    print("completed nonzeros", len(Y.todok()), "max abs", max(map(abs, Y)))
    return Y


def normalized_triple(B):
    return tuple(
        tuple(x if next(a for a in x if a) > 0 else -x) for x in B.columnspace()
    )


def chambers(G, Y):
    """Find exactly the triples that can start an upper crossing."""
    from itertools import product

    H = Y[:, 36:39].T * G * Y[:, 36:39]
    roots = []
    for a in product(range(-1, 2), repeat=3):
        x = S.Matrix(a)
        if (x.T * H * x)[0] == 1 and next(z for z in a if z) > 0:
            roots.append(x)
    assert len(roots) == 6
    possible = set()
    for triple in product(roots, repeat=3):
        X = S.Matrix.hstack(*triple)
        B = X.T * H * X
        if B.is_upper and B[0, 2] == 0 and abs(B[0, 1]) == abs(B[1, 2]) == 1:
            possible.add(normalized_triple(X))
    seen = set()
    X = S.eye(3)
    for i in range(4):
        seen.add(normalized_triple(X))
        X = replay(H, X, [1, 2])
    assert seen == possible and len(seen) == 4
    assert normalized_triple(X) == normalized_triple(S.eye(3))
    print("chain chambers", len(seen), "cyclic shifts verified")


def run(k, workers):
    G, L, D = sectors(k, workers)
    Q, path, r, labels = exterior(U, G, L, D)
    anchors = [1, 10, 71, 76] if k == 4 else [1, 11, 17, 30]
    jobs = [(labels[i - 1] - (33 if k == 4 else 10)) % Q.cols for i in anchors]
    global d
    d = direction(arb(1549) / 5000 if k == 4 else -arb(56) / 125)
    rays = pool_map(jobs, workers)
    direct = indices(frame, G, d, rays)
    for j, i in enumerate(anchors):
        assert direct[:, j] in (Q[:, i - 1], -Q[:, i - 1])
    print("direct exterior checks", *anchors)
    Y = finish(G, Q, r)
    if K == 4:
        chambers(G, Y)
    route = compare(G, Y)
    # Lift by stable extraction of the reference labels on consecutive flags.
    for s in range(k, 6):
        flags = [w for w in full_labels(5) if not any(desc(w)[s:])][::-1]
        positions = [i for i, w in enumerate(flags) if w in W]
        assert [flags[i] for i in positions] == W[::-1]
        cost = sum(i - j for j, i in enumerate(positions))
        print("lift", s, "extraction", cost, "total", cost + len(route))
    return dict(sector=intlist(D), sweep=path, columns=intlist(Y), word=route)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--workers",
        type=int,
        default=11 if "fork" in multiprocessing.get_all_start_methods() else 1,
    )
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--k", type=int, choices=[4, 5])
    args = parser.parse_args()
    for k in [args.k] if args.k else [4, 5]:
        certificate = run(k, args.workers)
        dest = Path(__file__).with_name(f"ig{k}10.json")
        if args.generate:
            dest.write_text(json.dumps(certificate) + "\n")
        else:
            assert certificate == json.loads(dest.read_text())
        print(
            "Verified enclosures, conditional integer identification and exact mutation replay."
        )

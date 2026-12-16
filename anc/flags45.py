"""Direct finite Laplace transport for symplectic Grassmannians of ranks 4 and 5.

Run with Python 3.12, python-flint 0.8.0, numpy 2.3.5 and sympy 1.14.0.
The accompanying paper proves the error estimates used here.
"""

import argparse
import json
import multiprocessing
from collections import Counter, deque
from fractions import Fraction
from functools import cache
from itertools import pairwise, permutations, product
from math import factorial, prod
from pathlib import Path

import numpy as np
import sympy as S
from flint import acb, acb_mat, acb_poly, acb_series, arb, ctx


def signed_key(x):
    return (x < 0, x)


def desc(w):
    return tuple(
        [int(signed_key(x) > signed_key(y)) for x, y in pairwise(w)] + [int(w[-1] < 0)]
    )


def inverse(w):
    v = [None] * len(w)
    for j, x in enumerate(w, 1):
        v[abs(x) - 1] = j if x > 0 else -j
    return tuple(v)


def right(w, i):
    if i == len(w) - 1:
        return w[:-1] + (-w[-1],)
    return w[:i] + (w[i + 1], w[i]) + w[i + 2 :]


def first(w):
    v = inverse(w)
    word = []
    while any(d := desc(v)):
        i = d.index(1)
        v = right(v, i)
        word.append(i)
    return word


def full_labels(n):
    # Indexing only. No full-flag matrix is computed.
    initial = tuple(range(1, n + 1))
    labels = {initial: 0}
    queue = deque(labels)
    while queue:
        w = queue.popleft()
        for i in range(n):
            u = right(w, i)
            if u in labels:
                continue
            labels[u] = len(labels)
            queue.append(u)
    return labels


def dem(E, j):
    F = Counter()
    n = len(next(iter(E)))
    for x, c in E.items():
        d = x[j] - (x[j + 1] if j + 1 < n else 0)
        for k in range(d + 1) if d >= 0 else range(d + 1, 0):
            y = list(x)
            if j + 1 < n:
                y[j] -= k
                y[j + 1] += k
            else:
                y[j] -= 2 * k
            F[tuple(y)] += c if d >= 0 else -c
    return Counter({a: b for a, b in F.items() if b})


@cache
def denominator(n):
    return vdm(tuple(reversed(range(1, n + 1))))


def vdm(x):
    return prod(x) * prod(a * a - b * b for j, a in enumerate(x) for b in x[j + 1 :])


@cache
def weyl(x):
    n = len(x)
    z, r = divmod(vdm(tuple(v + n - j for j, v in enumerate(x))), denominator(n))
    assert not r
    return z


def normalized(H, V):
    V = V.copy()
    G = V.T * H * V
    for i in range(V.cols):
        assert G[i, i] == 1
        Z = G[i + 1 :, i]
        V[:, i + 1 :] -= V[:, i] * Z.T
        G[i + 1 :, i + 1 :] -= Z * G[i, i + 1 :]
    B = V.T * H * V
    assert B.is_upper and all(a == 1 for a in B.diagonal())
    return V


def triangular(V):
    cols = []
    rows = []
    for _ in range(V.cols):
        for i in range(V.cols):
            if i in cols:
                continue
            support = [j for j in range(V.rows) if j not in rows and V[j, i]]
            if len(support) == 1 and abs(V[support[0], i]) == 1:
                rows.extend(support)
                cols.append(i)
                break
        else:
            break
    if len(rows) == V.cols:
        assert V[rows, cols].is_upper
    return rows, cols


def dominant(w):
    d = desc(inverse(w))
    return tuple(sum(d[i:]) for i in range(len(w)))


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


# Phase is the argument of the outgoing ray in the spectral plane.
# Values are specified exactly, followed by zero multiplicities.
cases = {
    (4, 2): (-381, 1000, 3),
    (5, 2): (-381, 1000, 4),
    (4, 3): (4073, 10000, 2),
    (4, 4): (4073, 10000, 1),
    (5, 3): (-1879, 5000, 0),
    (5, 4): (1549, 5000, 3),
    (5, 5): (-56, 125, 2),
}


def select(n, k):
    global rank, K, W, h, N, F, b0, index, H, J, A, T, I
    rank = n
    K = k
    W = [
        w
        for w in full_labels(n)
        if all(i == k or not d for i, d in enumerate(desc(w), 1))
    ]
    h = [len(first(w)) for w in W]
    N = len(W)
    F = max(h)
    b0 = (F + 1) // 2
    index = 2 * n + 1 - k
    assert F == k * (2 * n - k) - k * (k - 1) // 2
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
            for j in range(i, n):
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
    p, q, m = cases[rank, K]
    theta = arb(p) / q
    if rank == 4 and K > 2:
        theta = -arb.pi() / 2 - theta
    d = direction(theta)
    poly = (A / index).charpoly().as_poly()
    assert poly.gcd(poly.diff()).degree() == max(0, m - 1)
    assert min(i[0] for i in poly.monoms()) == m
    roots = acb_poly([int(v) for v in poly.all_coeffs()[::-1][m:]]).roots(
        tol=arb(2) ** (-ctx.prec + 32), maxprec=ctx.prec * 3
    )
    assert len(roots) == N - m and all(abs(v) < 25 for v in [u * index for u in roots])
    U = sorted([u * index for u in roots], key=lambda z: -float((z / d).imag))
    heights = [(z / d).imag for z in U]
    assert all(a - b > arb("0.0001") for a, b in pairwise(heights))
    assert all(abs(y) > arb("0.0001") for y in heights)
    cut = sum(y > 0 for y in heights)
    B, J0 = ball(A), ball(J)
    cols = []
    for i, u in enumerate(U):
        x = ball(S.eye(N)[:, 0])
        for j, v in enumerate(U + ([acb(0)] if m else [])):
            if j != i:
                x = (B * x - x * v) / (u - v)
        norm = (x.transpose() * J0 * x)[0, 0]
        assert abs(norm) > 0
        x = x / (acb(0, 1) * (-norm).sqrt() if norm.real < 0 else norm.sqrt())
        cols.append(x.entries())
    D = S.eye(N)
    kernel = A.nullspace()
    assert len(kernel) == m
    if m:
        Y = S.Matrix.hstack(*kernel)
        D[-m:, -m:] = Y.T * J * Y
        for v in kernel:
            cols.append([arb(int(t.p)) / int(t.q) for t in v])
    V = acb_mat(cols).transpose()
    U += [acb(0)] * m
    D0 = acb_mat([[arb(int(t.p)) / int(t.q) for t in row] for row in D.tolist()])
    assert (V.transpose() * J0 * V).contains(D0)
    C = D0.inv() * V.transpose() * J0 * ball(S.diag(*[2 * j - F for j in h])) * V / 2
    for i in range(N - m):
        assert C[i, i].contains(0)
        C[i, i] = 0
    assert (B * V - V * diag(U)).contains(acb_mat(N, N))
    bound = max(sum(abs(y) for y in row) for row in C.tolist())
    print("shape", rank, K, N, F, index, m, cut, "norm bound", float(bound), flush=True)
    assert bound < 40
    return U, V, C, d, cut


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
    pair = (x.real.str(450), x.imag.str(450))
    assert acb(*pair).contains(x)
    return pair


def levi(x):
    return tuple(sorted(x[:K])) + tuple(sorted(map(abs, x[K:])))


def data():
    def levi_dominant(x):
        return all(x[i] >= x[i + 1] for i in range(rank - 1) if i + 1 != K) and (
            rank == K or x[-1] >= 0
        )

    for t in T:
        for i in range(rank):
            if i + 1 != K:
                assert dem(t, i) == t
    mon = sorted({x for t in T for x in t})
    reps = sorted(x for x in mon if levi_dominant(x))
    longest = tuple(range(K, 0, -1)) + tuple(-i for i in range(K + 1, rank + 1))

    def decompose(t):
        rem = Counter(t)
        coeff = Counter()
        for x in sorted(reps, reverse=True):
            if not rem[x]:
                continue
            coeff[x] = rem[x]
            irr = {x: 1}
            for j in reversed(first(longest)):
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

    # Full Weyl polynomial on one monomial and one entire Levi character.
    D = np.array(
        [[weyl(tuple(u - i for u, i in zip(y, x))) for y in reps] for x in mon],
        dtype=np.int64,
    )
    assert (
        max(abs(int(D.min())), abs(int(D.max())))
        * int(np.max(np.abs(a).sum(axis=1))) ** 2
        < 2**63
    )
    H0 = S.Matrix((a @ D @ b).tolist())
    X = normalized(H0.T, S.eye(N))[:, ::-1]
    G = X.T * H0 * X
    return X, G


def diff(w):
    D = {tuple(range(1, rank + 1)): Fraction(1)}
    for i in first(w):
        E = Counter()
        for a, c in D.items():
            d = a[i] - a[i + 1] if i + 1 < rank else 2 * a[i]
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
            g = tuple(power(a))

            @cache
            def one(v, g=g):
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
    assert A.norm(S.oo) <= 48 and (index * H).norm(1) <= 48 and abs(z) > 255
    prev = acb_mat(N, N)
    total = acb_mat(N, N)
    delta = arb(2 * b0 - F) / 2
    for m in range(141):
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
    print("selected", len(rows), "of", N, flush=True)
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
    x, count = propagate(i, U, C, d, terms)
    out = [pack(y) for y in (V * x).entries()]
    print("column", i + 1, "steps", count, flush=True)
    return out


def pool_map(jobs, workers):
    if workers > 1:
        with multiprocessing.get_context("fork").Pool(min(workers, len(jobs))) as pool:
            return pool.map(send, jobs, chunksize=1)
    return list(map(send, jobs))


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


def run(n, k, workers):
    global U, V, C, d, terms
    ctx.prec = 920
    ctx.cap = 19
    terms = 390
    select(n, k)
    U, V, C, d, cut = spectral()
    X, G = data()
    g = gamma() * ball(X)
    turn = (
        diag([direction(arb.pi() * (2 * j - F) / 2) for j in h])
        * (-acb(0, arb.pi()) * ball(index * H)).exp()
    )
    err = (turn * g).transpose() * ball(J) * g - ball(G)
    assert err.contains(acb_mat(N, N)) and maxabs(err) < arb("1e-100")
    print("frame verified", flush=True)
    count = N - cases[n, k][2]
    # Always identify columns by the independently certified height order.
    work = [propagate(i, U, C, d, 0)[1] for i in range(count)]
    jobs = sorted(range(count), key=lambda i: -work[i])
    long = [i for i in jobs if work[i] > 70]
    short = [i for i in jobs if i not in long]
    rays = {}
    if long:
        old = U
        ctx.prec = 1408
        terms = 680
        U, V, C, d, cut2 = spectral()
        assert cut == cut2 and all(x.overlaps(y) for x, y in zip(old, U))
        rays.update(zip(long, pool_map(long, workers)))
        print("extended transports", len(long), flush=True)
        ctx.prec = 920
        terms = 390
    if short:
        rays.update(zip(short, pool_map(short, workers)))
    Q = indices(g, G, d, [rays[i] for i in range(count)])
    assert (Q.T * G * Q).is_upper and all(t == 1 for t in (Q.T * G * Q).diagonal())
    print("exterior verified", flush=True)
    return finish(G, Q, cut)


def representative(x):
    return tuple(x if next(a for a in x if a) > 0 else -x)


def trial_roots(P, G):
    # This search only proposes a completion. The independent enumeration
    # in central_orbit proves exhaustiveness for the resulting metric.
    L = {
        representative(P[:, j])
        for j in range(P.cols)
        if (P[:, j].T * G * P[:, j])[0] == 1
    }
    while True:
        M = list(map(S.Matrix, sorted(L)))
        for x, y in product(M, repeat=2):
            L.add(representative(x - (x.T * (G + G.T) * y)[0] * y))
        if len(L) == len(M):
            return S.Matrix.hstack(*M)


def central_orbit(E):
    m = E.rows
    R = (E + E.T) / 2
    assert all(R[:i, :i].det() > 0 for i in range(1, m + 1))
    inv = R.inv()
    bounds = [int(S.floor(S.sqrt(z))) for z in inv.diagonal()]
    roots = []
    for t in product(*(range(-b, b + 1) for b in bounds)):
        x = S.Matrix(t)
        if (x.T * E * x)[0] == 1 and representative(x) == t:
            roots.append(t)
    B = S.Matrix(roots).T
    D = B.T * E * B
    all_lists = {a for a in permutations(range(len(roots)), m) if D[a, a].is_upper}
    start = tuple(roots.index(t) for t in map(tuple, S.eye(m).tolist()))
    queue = deque([start])
    seen = {start}
    while queue:
        a = queue.popleft()
        for i in range(m - 1):
            j, k = a[i : i + 2]
            l = roots.index(representative(B[:, j] - D[j, k] * B[:, k]))
            b = a[:i] + (k, l) + a[i + 2 :]
            if b not in seen:
                queue.append(b)
                seen.add(b)
    assert seen == all_lists
    print("central roots modulo sign", len(roots), "lists", len(seen))
    return len(roots), len(seen)


def finish(G, Q, cut):
    m = N - Q.cols
    if m:
        P = project(G, Q, cut)
        D = trial_roots(P, G)
        E = D.T * G * D
        for a in permutations(range(D.cols), m):
            if not E[a, a].is_upper:
                continue
            M = Q[:, :cut].row_join(D[:, a]).row_join(Q[:, cut:])
            if len(triangular(M)[0]) == N:
                break
        else:
            raise AssertionError("No compatible completion")
        summary = central_orbit(E[a, a])
    else:
        M = Q
        summary = (0, 1)
    exceptional(G, M)
    path = compare(G, M)
    return {"columns": intlist(M), "central": summary, "mutations": path}


def check_integer_part(n, k, record):
    """Reproduce the lattice proof with supplied exterior columns only."""
    select(n, k)
    _, G = data()
    M = S.Matrix(record["columns"]).T
    assert M.shape == (N, N) and all(x.is_Integer for x in M)
    m = cases[n, k][2]
    cut = {
        (4, 2): 11,
        (4, 3): 15,
        (4, 4): 7,
        (5, 2): 18,
        (5, 3): 40,
        (5, 4): 36,
        (5, 5): 15,
    }[n, k]
    Q = M[:, :cut].row_join(M[:, cut + m :])
    actual = finish(G, Q, cut)
    assert actual["columns"] == record["columns"]
    assert list(actual["central"]) == record["central"]
    assert actual["mutations"] == record["mutations"]
    return actual


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--case", type=int, nargs=2, metavar=("n", "k"))
    parser.add_argument(
        "--out", type=Path, help="write verified columns and signed words as JSON"
    )
    parser.add_argument(
        "--replay",
        type=Path,
        help="integer part only, using the given certificate JSON",
    )
    args = parser.parse_args()
    if args.replay:
        records = json.loads(args.replay.read_text())
        print(
            "Integer replay only. The exterior identification is not tested in this mode."
        )
    results = {}
    for n, k in [tuple(args.case)] if args.case else sorted(cases):
        key = str(n) + str(k)
        print("Case", n, k, flush=True)
        if args.replay:
            results[key] = check_integer_part(n, k, records[key])
        else:
            results[key] = run(n, k, args.workers)
    if args.out:
        args.out.write_text(json.dumps(results, indent=1))
    print("All selected comparisons verified.")

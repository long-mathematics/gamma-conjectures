"""Certified Gamma indices and signed mutations on the isotropic Grassmannian IG(3,10)."""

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
    global K, W, h, N, F, half, index, H, J, A, T, I
    K = k
    W = [
        w
        for w in full_labels(5)
        if all(i == k or not d for i, d in enumerate(desc(w), 1))
    ]
    h = [len(first(w)) for w in W]
    N = len(W)
    F = max(h)
    half = F // 2
    index = 11 - k
    assert (k, N, F) == (3, 80, 18)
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
    assert A.norm(S.oo) == 40
    poly = (A / 8).charpoly().as_poly()
    assert poly.gcd(poly.diff()).degree() == 0 and poly.nth(0) != 0
    roots = acb_poly([int(v) for v in poly.all_coeffs()[::-1]]).roots(
        tol=arb(2) ** (-ctx.prec + 30), maxprec=ctx.prec * 3
    )
    roots = [u * 8 for u in roots]
    assert len(roots) == 80 and all(abs(v) < 24 for v in roots)
    d = acb(0, arb(81) / 400).exp()
    angle = arb.pi() / 8
    U0 = sorted(
        [v for v in roots if abs(v.arg()) < angle], key=lambda u: -float((u / d).imag)
    )
    assert len(U0) == 10 and all(abs(v.arg()) < arb("0.25") for v in U0)
    assert all(((u - v) / d).imag > arb("0.4") for u, v in zip(U0, U0[1:]))
    omega = acb(0, -arb.pi() / 4).exp()
    U = [u * omega**j for j in range(8) for u in U0]
    assert all(abs(u - v) > 0 for i, u in enumerate(U) for v in U[:i])
    assert all(abs(((u - v) / d).imag) > 0 for i, u in enumerate(U) for v in U[:i])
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
    # degree-shifted rotations preserving J
    V = acb_mat(
        [
            [x * omega ** (j * (half - h[i])) for i, x in enumerate(col)]
            for j in range(8)
            for col in cols
        ]
    ).transpose()
    assert (V.transpose() * J0 * V).contains(I)
    C = V.transpose() * J0 * ball(S.diag(*[d - half for d in h])) * V
    for i in range(N):
        assert C[i, i].contains(0)
        C[i, i] = 0
    assert all(sum(abs(x) for x in row) < 32 for row in C.tolist())
    assert (B * V - V * diag(U)).contains(acb_mat(N, N))
    return U, V, C, d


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
                m = k + half * first_step
                b = X * (half + 1 - m) - C * X
                X = acb_mat(N, 1, [a * y / m for a, y in zip(q, b.entries())])
                if first_step:
                    X[i, 0] = -sum(C[i, j] * X[j, 0] for j in range(N)) / k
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


def pack(x):
    pair = (x.real.str(220), x.imag.str(220))
    assert acb(*pair).contains(x)
    return pair


def levi(x):
    return tuple(sorted(x[:3])) + tuple(sorted(map(abs, x[3:])))


def data():
    for t in T:
        for i in (0, 1, 3, 4):
            assert dem(t, i) == t
    mon = sorted({x for t in T for x in t})
    reps = sorted({x for x in mon if x[0] >= x[1] >= x[2] and x[3] >= x[4] >= 0})

    def decompose(t):
        rem = Counter(t)
        coeff = Counter()
        for x in sorted(reps, reverse=True):
            if not rem[x]:
                continue
            coeff[x] = rem[x]
            irr = {x: 1}
            for j in [0, 1, 0, 3, 4, 3, 4]:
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
                    weyl((u - i + t, v - j + t, w - k + t, x - l, y - m))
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
        return [x / (2 * pi) ** half for x in out]

    return acb_mat([row(w) for w in W])


def infinity(z):
    R = ball(index * H)
    B = ball(A)
    L = z.log() - acb(0, arb.pi())
    Rpow = [I]
    for _ in range(F):
        Rpow.append(Rpow[-1] * R)
    assert A.norm(S.oo) <= 40 and (index * H).norm(1) <= 40 and abs(z) > 255
    prev = acb_mat(N, N)
    total = acb_mat(N, N)
    for m in range(121):
        src = B * (prev * R - prev * m) / z
        cur = acb_mat(N, N)
        if m <= F:
            f = (
                acb_series([m + 1, -1], prec=19).gamma()
                * acb_series([0, L], prec=19).exp()
            )
            fac = (-1) ** (m + half) / z ** (m + 1)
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


# Zero-based indices in U. These long contours need tighter Taylor bounds.
LONG = {
    30,
    33,
    34,
    35,
    36,
    38,
    40,
    41,
    43,
    44,
    45,
    46,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
    59,
    60,
    62,
    63,
    64,
    65,
    66,
}


def transport(job):
    i, straight = job
    steps = 660 if straight and i in LONG else 340
    b, _ = propagate(i, U, C, final_direction if straight else initial_direction, steps)
    return [pack(x) for x in (V * b).entries()]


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


def height_order(labels, phase):
    direction = acb(0, phase).exp()
    heights = {i: (U[(i - 30) % 80] / direction).imag for i in labels}
    result = sorted(labels, key=lambda i: -float(heights[i]))
    assert all(heights[i] > heights[j] for i, j in zip(result, result[1:]))
    if len(labels) == 80:
        assert all(
            heights[i] - heights[j] > arb("0.043") for i, j in zip(result, result[1:])
        )
    return result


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


def sweep(phi):
    groups = [list(range(i * 10, i * 10 + 10)) for i in range(8)]
    phases = [
        (3 - i) * arb.pi() / 4 + (1 if i < 4 else -1) * arb(3) / 10 for i in range(8)
    ]
    steps = []
    # Each sector moves independently inside its cone.
    for i, S0 in enumerate(groups):
        steps += word(S0, height_order(S0, phases[i]), -1 if i < 4 else 1, 10 * i)
    # Sweep inwards from both ends. Joins require no exchanges.
    upper = []
    for j in range(4):
        act = upper + height_order(groups[j], phases[j])
        assert act == height_order(act, phases[j])
        upper = height_order(act, phases[j + 1] if j < 3 else phi)
        steps += word(act, upper, 1)
    lower = []
    for j in range(7, 3, -1):
        act = height_order(groups[j], phases[j]) + lower
        assert act == height_order(act, phases[j])
        lower = height_order(act, phases[j - 1] if j > 4 else phi)
        steps += word(act, lower, -1, 10 * j)
    assert upper + lower == height_order(list(range(80)), phi)
    return steps, upper + lower


def replay(G, M, steps):
    """Use Python integers for both mutable columns and their Euler images."""
    B = np.array(M, dtype=object)
    P = np.array(G, dtype=object) @ B
    for x in steps:
        j = abs(x)
        assert 1 <= j < N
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


def run(workers, sector_only=False):
    global U, V, C, initial_direction, final_direction
    ctx.prec = 840
    ctx.cap = 19
    select(3)
    U, V, C, initial_direction = spectral()
    print("IG(3,10) simple spectrum, 80 roots, 10 orbits", flush=True)
    phi = -arb(1879) / 5000
    final_direction = acb(0, phi).exp()
    rotations, labels = sweep(phi)
    checks = [] if sector_only else list(range(N))
    jobs = [(j, False) for j in range(10)] + [
        ((labels[i] - 30) % 80, True) for i in checks
    ]

    def batch(jobs):
        if workers > 1:
            with multiprocessing.get_context("fork").Pool(workers) as pool:
                return pool.map(transport, jobs, chunksize=1)
        return list(map(transport, jobs))

    # The height order of the ten representatives fixes the same indexing
    # at both precisions. Use the same J-normalization up to signs.
    low = [job for job in jobs if not job[1] or job[0] not in LONG]
    high = [job for job in jobs if job[1] and job[0] in LONG]
    packed = dict(zip(low, batch(low)))
    if high:
        old = U
        ctx.prec = 1344
        U, V, C, initial_direction = spectral()
        assert all(a.overlaps(b) for a, b in zip(old, U))
        final_direction = acb(0, -arb(1879) / 5000).exp()
        packed.update(zip(high, batch(high)))
    results = [packed[job] for job in jobs]
    ctx.prec = 840
    final_direction = acb(0, phi).exp()
    print("outgoing Taylor steps verified", flush=True)
    X, G, L = data()
    g = gamma() * ball(X)
    turn = (
        diag([(-1) ** (j - half) for j in h])
        * (-acb(0, arb.pi()) * ball(index * H)).exp()
    )
    err = (turn * g).transpose() * ball(J) * g - ball(G)
    assert err.contains(acb_mat(N, N)) and maxabs(err) < arb("1e-100")
    D = indices(g, G, initial_direction, results[:10])
    block = L**-3 * D
    blocks = [block]
    for j in range(7):
        blocks.append(L * blocks[-1])
    M = S.Matrix.hstack(*blocks)
    exceptional(G, M)
    print("sector columns", len(D.todok()), "nonzero coordinates, 8 blocks")
    rows, cols = triangular(M)
    assert len(rows) == 76
    rem = M[
        [i for i in range(N) if i not in rows], [i for i in range(N) if i not in cols]
    ]
    assert rem == S.Matrix(
        [[0, 0, 0, -1], [0, -1, 45, 10], [1, 0, 1, 10], [-1, 45, -2025, -450]]
    )
    assert (M[:, 77].T * G * M[:, 78])[0] == -45
    assert len(triangular(replay(G, M, [-78]))[0]) == N
    print("block pivots", len(rows), "after left move 78", N)
    B = replay(G, M, rotations)
    exceptional(G, B)
    print("sweep", len(rotations), "moves, target phase -1879/5000")
    if checks:
        more = indices(g, G, final_direction, results[10:])
        for j, i in enumerate(checks):
            assert more[:, j] in (B[:, i], -B[:, i])
    print("direct checks at final phase", len(checks))
    print("straight basis nonzeros", len(B.todok()), "max abs", max(map(abs, B)))
    path = compare(G, B)
    for s in (3, 4, 5):
        labels = [w for w in full_labels(5) if not any(desc(w)[s:])][::-1]
        keep = [i for i, w in enumerate(labels) if w in W]
        assert [labels[i] for i in keep] == W[::-1]
        cost = sum(i - j for j, i in enumerate(keep))
        print(
            "lift",
            s,
            "rank",
            len(labels),
            "extraction",
            cost,
            "total",
            cost + len(path),
        )
    return dict(sector=intlist(D), sweep=rotations, columns=intlist(B), word=path)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    p = argparse.ArgumentParser()
    p.add_argument("--generate", action="store_true")
    p.add_argument(
        "--workers",
        type=int,
        default=16 if "fork" in multiprocessing.get_all_start_methods() else 1,
    )
    p.add_argument(
        "--sector-only",
        action="store_true",
        help="Recover the final basis using rotations and skip the 80 direct cross-checks",
    )
    args = p.parse_args()
    if args.sector_only and args.generate:
        p.error("Regenerate only after checking the direct transports")
    result = run(args.workers, args.sector_only)
    dest = Path(__file__).with_name("ig310.json")
    if args.generate:
        dest.write_text(json.dumps(result) + "\n")
    else:
        assert result == json.loads(dest.read_text())
    print("Verified integer enclosures under integrality and exact mutation replay.")

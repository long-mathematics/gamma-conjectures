"""Gamma II test on LG(6,12). See README.md for the proof and replay modes.

The reference ordering, integer replay and ray recursions use the
rank-four/five verifier unchanged. The three adapted routines below use
the same variables, specialized to dimension 21 and 64 columns.
"""

import argparse
import json
import sys
from pathlib import Path
from collections import Counter

import sympy as S
from flint import acb, acb_mat, acb_poly, acb_series, arb, ctx
from itertools import pairwise

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "anc"))
import flags45 as f
from flags45 import first, dem, weyl, normalized, ball, direction, diag, inflate, maxabs


def setup():
    global rank, K, W, h, N, F, b0, index, H, J, A, T, I
    rank = K = 6
    f.cases[6, 6] = (123, 1000, 1)
    ctx.prec = 920
    ctx.cap = 22
    f.select(6, 6)
    W, h, N, F, b0, index, H, J, A, T, I = (
        f.W,
        f.h,
        f.N,
        f.F,
        f.b0,
        f.index,
        f.H,
        f.J,
        f.A,
        f.T,
        f.I,
    )
    assert (N, F, b0, index) == (64, 21, 11, 7)


def spectral():
    p, q, m = f.cases[rank, K]
    theta = arb(p) / q
    d = direction(theta)
    poly = (A / index).charpoly().as_poly()
    assert poly.gcd(poly.diff()).degree() == max(0, m - 1)
    assert min(i[0] for i in poly.monoms()) == m
    roots = acb_poly([int(v) for v in poly.all_coeffs()[::-1][m:]]).roots(
        tol=arb(2) ** (-ctx.prec + 32), maxprec=ctx.prec * 3
    )
    assert len(roots) == N - m and all(abs(v) < 29 for v in [u * index for u in roots])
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
    assert bound < 24 and cut == 30
    return U, V, C, d, cut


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

    # Evaluate the full Weyl polynomial on a monomial and a Levi highest
    # weight with Python integers throughout. Skip unused pairs.
    expanded = [decompose(t) for t in T]
    assert all(all(isinstance(z, int) for z in t.values()) for t in T + expanded)

    @f.cache
    def chi(i, y):
        return sum(
            c * weyl(tuple(a - b for a, b in zip(y, x))) for x, c in T[i].items()
        )

    H0 = S.Matrix(
        [
            [sum(c * chi(i, y) for y, c in rep.items() if c) for rep in expanded]
            for i in range(N)
        ]
    )
    X = normalized(H0.T, S.eye(N))[:, ::-1]
    return X, X.T * H0 * X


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
    for m in range(141):
        src = B * (prev * R - prev * (m + delta)) / z
        cur = acb_mat(N, N)
        if m <= F:
            f = (
                acb_series([m + 1 + delta, -1], prec=22).gamma()
                * acb_series([0, L], prec=22).exp()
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


def run(workers):
    U, V, C, d, cut = spectral()
    X, G = data()
    g = f.gamma() * ball(X)
    turn = (
        diag([direction(arb.pi() * (2 * j - F) / 2) for j in h])
        * (-acb(0, arb.pi()) * ball(index * H)).exp()
    )
    err = (turn * g).transpose() * ball(J) * g - ball(G)
    assert err.contains(acb_mat(N, N)) and maxabs(err) < arb("1e-100")
    print("frame verified", flush=True)
    count = 63
    # Always identify columns by the independently certified height order.
    work = [f.propagate(i, U, C, d, 0)[1] for i in range(count)]
    jobs = sorted(range(count), key=lambda i: -work[i])
    long = [i for i in jobs if work[i] > 70]
    short = [i for i in jobs if i not in long]
    rays = {}
    if long:
        old = U
        ctx.prec = 1408
        f.terms = 680
        U, V, C, d, cut2 = spectral()
        assert cut == cut2 and all(x.overlaps(y) for x, y in zip(old, U))
        f.U, f.V, f.C, f.d = U, V, C, d
        rays.update(zip(long, f.pool_map(long, workers)))
        print("extended transports", len(long), flush=True)
        ctx.prec = 920
    f.terms = 400
    if short:
        f.U, f.V, f.C, f.d = U, V, C, d
        rays.update(zip(short, f.pool_map(short, workers)))
    Q = indices(g, G, d, [rays[i] for i in range(count)])
    assert (Q.T * G * Q).is_upper and all(t == 1 for t in (Q.T * G * Q).diagonal())
    print("exterior verified", flush=True)
    return f.finish(G, Q, cut)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    setup()
    if args.replay:
        print("Integer replay only. This assumes the exterior columns.")
        record = json.loads(args.replay.read_text())
        M = S.Matrix(record["columns"]).T
        assert M.shape == (64, 64) and all(x.is_Integer for x in M)
        _, G = data()
        out = f.finish(G, M[:, :30].row_join(M[:, 31:]), 30)
        assert json.loads(json.dumps(out)) == record
    else:
        out = run(args.workers)
    assert len(out["mutations"]) == 215 and sum(i > 0 for i in out["mutations"]) == 191
    if args.out:
        args.out.write_text(json.dumps(out) + "\n")
    print("LG(6,12) comparison verified.")

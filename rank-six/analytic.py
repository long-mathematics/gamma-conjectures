"""Check the rank-six sector inputs against the quantum Chevalley operator.

Run one k at a time with Python 3.12 and the pinned requirements.
The proof gives the norm estimates used by these enclosures.
"""

import argparse
import json
import sys
from itertools import pairwise
from pathlib import Path

import sympy as S
from flint import acb, acb_mat, acb_poly, acb_series, arb, ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "anc"))
import flags45 as f
from flags45 import ball, diag, direction, inflate, maxabs

# zero multiplicity, sector center and outgoing phase (both in 1/10000 radians)
cases = {2: (5, 1428, 1917), 3: (0, 0, 2635), 4: (6, 3364, 4920), 5: (0, 2717, 5546)}


def setup(k):
    global N, F, b0, A, H, J, I, h, r, m, center, phase
    ctx.prec = 1100
    ctx.cap = 27
    f.select(6, k)
    N, F, b0, A, H, J, I, h, r = (f.N, f.F, f.b0, f.A, f.H, f.J, f.I, f.h, f.index)
    m, c, p = cases[k]
    center, phase = arb(c) / 10000, arb(p) / 10000
    assert F <= 26 and r == 13 - k and abs(center - phase) < arb.pi() / r


def integer(x, tolerance):
    z = x.unique_fmpz()
    assert z is not None and abs(x - z) < tolerance
    return int(z)


def euler(matrix):
    tol = arb("1e-40")
    return S.Matrix(N, N, [integer(x, tol) for x in matrix.entries()])


def frame():
    raw = f.gamma()
    grading = diag([direction(arb.pi() * (2 * j - F) / 2) for j in h])
    half = (-acb(0, arb.pi()) * ball(r * H)).exp()
    left = (grading * half * raw).transpose() * ball(J)
    g0 = euler(left * raw)
    change = f.normalized(g0.T, S.eye(N))[:, ::-1]
    g = raw * ball(change)
    gram = change.T * g0 * change
    translated = (acb(0, 2 * arb.pi()) * ball(H)).exp() * g
    twist = gram.inv() * euler(ball(change).transpose() * left * translated)
    assert twist.T * gram * twist == gram
    return gram, twist, g


def spectrum():
    poly = A.charpoly().as_poly()
    assert poly.gcd(poly.diff()).degree() == max(m - 1, 0)
    assert min(j[0] for j in poly.monoms()) == m
    coeff = [int(v) for v in poly.all_coeffs()[: N - m + 1]]
    u = acb_poly(coeff[::-1]).roots(
        tol=arb(2) ** (-ctx.prec + 32), maxprec=ctx.prec * 3
    )
    assert len(u) == N - m and all(0 < abs(x) < 36 for x in u)
    u.sort(key=lambda x: float(x.arg()))
    # Horner vectors for Q(A)/(A-u) applied to the unit, Q squarefree.
    e = S.eye(N)[:, 0]
    vs = [e]
    if m:
        coeff.append(0)
    for c in coeff[1:-1]:
        vs.append(A * vs[-1] + c * e)
    assert A * vs[-1] + coeff[-1] * e == S.zeros(N, 1)
    powers = []
    for x in u:
        row = [acb(1)]
        for _ in range(len(vs) - 1):
            row.append(row[-1] * x)
        powers.append(row[::-1])
    vectors = ball(S.Matrix.hstack(*vs)) * acb_mat(powers).transpose()
    pairing = ball(J)
    cols = []
    for x in vectors.transpose().tolist():
        v = acb_mat(N, 1, x)
        norm = (v.transpose() * pairing * v)[0, 0]
        assert abs(norm) > 0
        root = acb(0, 1) * (-norm).sqrt() if norm.real < 0 else norm.sqrt()
        cols.append((v / root).entries())
    metric = ball(S.eye(N))
    kernel = A.nullspace()
    assert len(kernel) == m
    if m:
        y = S.Matrix.hstack(*kernel)
        central = y.T * J * y
        assert central.det() != 0
        for i, vec in enumerate(kernel):
            cols.append([arb(int(t.p)) / int(t.q) for t in vec])
            for j in range(m):
                t = central[i, j]
                metric[N - m + i, N - m + j] = arb(int(t.p)) / int(t.q)
    u += [acb(0)] * m
    v = acb_mat(cols).transpose()
    assert (v.transpose() * pairing * v).contains(metric)
    assert (ball(A) * v - v * diag(u)).contains(acb_mat(N, N))
    twice_mu = ball(S.diag(*[2 * j - F for j in h]))
    c = metric.inv() * v.transpose() * pairing * twice_mu * v / 2
    for i in range(N - m):
        assert c[i, i].contains(0)
        c[i, i] = 0
    assert all(sum(abs(x) for x in row) < 85 for row in c.tolist())
    return u, v, c


def sector(u, d):
    # The open sector can contain at most one pole in each rotation orbit.
    ids = [
        i for i in range(N - m) if abs((u[i] / direction(center)).arg()) < arb.pi() / r
    ]
    assert len(ids) * r == N - m
    heights = sorted([(x / d).imag for x in u[: N - m]] + [arb(0)], key=float)
    assert all(b - a > arb("0.0001") for a, b in pairwise(heights))
    return sorted(ids, key=lambda i: -float((u[i] / d).imag))


def rays(k, workers):
    ctx.prec = 930
    f.U, f.V, f.C = spectrum()
    f.d = direction(phase)
    f.terms = 500 if k == 4 else 420
    ids = sector(f.U, f.d)
    jobs = sorted(ids, key=lambda i: -f.propagate(i, f.U, f.C, f.d, 0)[1])
    out = dict(zip(jobs, f.pool_map(jobs, workers)))
    return acb_mat([[acb(*x) for x in out[i]] for i in ids]).transpose()


def infinity(z):

    index = r
    R = ball(index * H)
    B = ball(A)
    L = z.log() - acb(0, arb.pi())
    Rpow = [I]
    for _ in range(F):
        Rpow.append(Rpow[-1] * R)
    assert A.norm(S.oo) <= 63 and (index * H).norm(1) <= 63 and abs(z) > 255
    assert 5 * 63 * 529 < 6 * 255 * 112
    prev = acb_mat(N, N)
    total = acb_mat(N, N)
    delta = arb(2 * b0 - F) / 2
    for m in range(201):
        src = B * (prev * R - prev * (m + delta)) / z
        cur = acb_mat(N, N)
        if m <= F:
            f = (
                acb_series([m + 1 + delta, -1], prec=27).gamma()
                * acb_series([0, L], prec=27).exp()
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
    return inflate(total, 2 * err)


def pair(gram, g, p, vectors):
    ctx.prec = 920
    endpoint = 256 * direction(phase)
    right = ball(J) * ((I * endpoint - ball(A)) * vectors)
    a = ball(gram.inv()) * (g.transpose() * (p.transpose() * right))
    columns = []
    for row in a.transpose().tolist():
        v = [integer(x, arb("1e-16")) for x in row]
        if next(j for j in v if j) < 0:
            v = [-x for x in v]
        columns.append(v)
    return S.Matrix(columns).T


def compare(k, gram, twist, seed):
    data = json.loads((HERE / f"ig{k}.json").read_text())
    for key, x in (("euler", gram), ("twist", twist), ("seed", seed)):
        assert all(y.is_Integer for y in x)
        assert data[key] == [
            {str(i): t for i, t in enumerate(row, 1) if t} for row in f.intlist(x)
        ]
    print(f"IG({k},12)  verified G, L and {seed.cols} seed columns", flush=True)


def main(k, workers):
    setup(k)
    gram, twist, g = frame()
    print("Reference frame complete", flush=True)
    ctx.prec = 920
    p = infinity(256 * direction(phase))
    print("Calibration at infinity complete", flush=True)
    vectors = rays(k, workers)
    compare(k, gram, twist, pair(gram, g, p, vectors))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O or -OO")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("k", type=int, choices=cases)
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    main(args.k, args.workers)

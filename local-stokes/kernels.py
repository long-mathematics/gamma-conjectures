"""Check small Euler kernels and compressed gradings on even-plane quotients."""

from itertools import combinations, product
from math import comb
from pathlib import Path
import sys
from flint import fmpz_mat, fmpq_mat, fmpq, fmpq_poly

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "anc"))
from flags45 import first, signed_key


def spectrum(n, k):
    assert 2 <= k <= n and k % 2 == 0
    r = 2 * n + 1 - k
    f = k * (2 * n - k) - k * (k - 1) // 2

    def minimal(x):
        return tuple(sorted(x[:k], key=signed_key)) + tuple(sorted(map(abs, x[k:])))

    W = [[] for _ in range(r)]
    deg = {}
    for I in combinations(range(1, n + 1), k):
        rem = [i for i in range(1, n + 1) if i not in I]
        for signs in product((-1, 1), repeat=k):
            w = minimal([a * b for a, b in zip(I, signs)] + rem)
            deg[w] = len(first(w))
            W[deg[w] % r].append(w)
    assert len(deg) == 2**k * comb(n, k) and max(deg.values()) == f
    index = {w: j for ws in W for j, w in enumerate(ws)}
    B = []
    K = []
    for t, ws in enumerate(W):
        A = fmpz_mat(len(W[(t + 1) % r]), len(ws))
        for col, w in enumerate(ws):
            for i in range(k):
                for j in range(i, n):
                    for sign in (-1, 1) if i < j else (-1,):
                        y = list(w)
                        y[i], y[j] = sign * w[j], sign * w[i]
                        d = 1 if i == j or j >= k else 1 - sign
                        v = minimal(y)
                        if d and deg[v] - deg[w] in (1, 1 - r * d):
                            A[index[v], col] += d
        B.append(A)
        Z, m = A.nullspace()
        K.append(
            fmpz_mat(len(ws), m, [Z[i, j] for i in range(len(ws)) for j in range(m)])
        )
    L = B[0]
    for b in B[1:]:
        L = b * L
    poly = L.charpoly()
    while not poly[0]:
        poly = poly.right_shift(1)
    nonzero = poly.degree() * r
    dim = sum(z.ncols() for z in K)
    assert nonzero + dim == len(deg)
    # Use a cyclic product. The characteristic polynomial away from zero is
    # obtained by the substitution s -> s^r.
    repeat = poly.gcd(poly.derivative()).degree() * r
    char = fmpq_poly([1])
    pair = {}
    grade = {}
    for t, ws in enumerate(W):
        comp = (f - t) % r
        m = K[t].ncols()
        P = fmpz_mat(len(W[comp]), len(ws))
        for j, w in enumerate(ws):
            v = minimal([-x for x in w])
            assert deg[v] == f - deg[w]
            P[index[v], j] = 1
        pair[t] = P
        if not m:
            continue
        C = K[comp].transpose() * P
        D = C * K[t]
        assert D.nrows() == D.ncols() and D.det() != 0
        Z = K[t] * 1
        for i, w in enumerate(ws):
            for j in range(m):
                Z[i, j] *= 2 * deg[w] - f
        H = fmpq_mat(D).inv() * fmpq_mat(C * Z) / 2
        grade[t] = H
        char *= H.charpoly()
    for t, b in enumerate(B):
        assert pair[(t + 1) % r] * b == B[(f - t - 1) % r].transpose() * pair[t]
    d = k // 2
    h = n - k
    # Weights of the gradient algebra, indexed by diagrams in d x h.
    expected = fmpq_poly([1])
    exps = []
    for I in combinations(range(h + d), d):
        w = fmpq(2 * sum(I) - d * (d - 1) - d * h, 2 * (n - d + 1))
        expected *= fmpq_poly([-w, 1])
        exps.append(w)
    res = char // expected
    assert res * expected == char
    if max(exps) == fmpq(1, 2) and res.degree() == 0:
        checked = 0
        for t, H in grade.items():
            m = H.ncols()
            L = (
                2 * H
                - fmpq_mat(m, m, [int(i == j) for i in range(m) for j in range(m)])
            ).numer_denom()[0]
            U, a = L.nullspace()
            if not a:
                continue
            checked += a
            assert a == 1
            x = K[t] * fmpz_mat(m, 1, [U[i, 0] for i in range(m)])

            def twice_mu(X, j):
                return fmpz_mat(
                    X.nrows(),
                    1,
                    [(2 * deg[w] - f) * X[i, 0] for i, w in enumerate(W[j])],
                )

            u = (t - 1) % r
            assert (f - u) % r == t
            # Solve H_div y = (2 mu - 1)x with y orthogonal to ker H_div.
            cols = B[u].ncols()
            C = K[t].transpose() * pair[u]
            system = fmpq_mat(B[u].tolist() + C.tolist())
            right = fmpq_mat((twice_mu(x, t) - x).tolist() + [[0]] * m)
            aug = fmpq_mat([a + b for a, b in zip(system.tolist(), right.tolist())])
            red, rank = aug.rref()
            assert rank == cols
            y = fmpq_mat(cols, 1, [red[i, cols] for i in range(cols)])
            assert system * y == right
            obstruction = (fmpq_mat(twice_mu(x, t).transpose() * pair[u]) * y)[0, 0]
            assert obstruction == 0
            print("  resonance input residue", t, "obstruction", obstruction)
        assert checked == 1
    print(
        f"IG({k},{2 * n}) N={len(deg)} nullity={dim} repeated nonzero excess={repeat} rectangle={len(exps)} range={min(exps)},{max(exps)} extra={res}",
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    if len(sys.argv) > 1:
        spectrum(*map(int, sys.argv[1:]))
    else:
        for n, k in [(5, 4), (6, 4), (7, 4), (7, 6), (8, 4), (8, 6)]:
            spectrum(n, k)

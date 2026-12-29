"""A dense check of selected IG(3,14) columns using the earlier Python transport."""
import sys
from pathlib import Path

from flint import acb_mat, arb, ctx
from assemble import extract, load, matrix, restore
from geometry import Space
from rays import angles, columns
from spectrum import setup, unpack, cis
from reference import status
import flags45 as f


def check(folder, indices):
    import json
    ctx.prec = 1280
    X = Space(7, 3)
    f.N, f.b0 = X.hdim, (X.dim + 1) // 2
    G, L, _ = restore(X, folder)
    g = load(X, folder / "g7-3.arb")
    p = load(X, folder / "p7-3.arb")
    seed = json.loads((folder / "seed7-3.json").read_text())
    center, phase = angles(X)
    U, S, C, omega, _ = setup(X, center, phase)
    V, M = unpack(X, S, C, omega, True)
    diag = f.diag(U)
    N = f.N
    assert (acb_mat(X.A) * V).overlaps(V * diag)
    direct = V.solve(f.diag([d - arb(X.dim) / 2 for d in X.h]) * V)
    assert direct.overlaps(M)
    for j in range(X.r * len(seed)):
        direct[j, j] = 0
    norm = max(sum(abs(z) for z in row) for row in direct.tolist())
    order = 640
    assert norm < 200
    assert arb("0.37") * (1 + norm / order) < arb("0.5")
    # The old driver uses 80*d and 256*d. Scaling d changes the intermediate
    # point to U[i]+120*exp(i*phase) and preserves the final endpoint at 384.
    status("setup", float(norm))
    for i in indices:
        v, count = f.propagate(i, U, direct, cis(phase) * 3 / 2, order)
        Y = V * v
        M0 = extract(X, G, g, p, Y)
        assert M0 == matrix(N, [seed[i]])
        other = columns(X, folder / "7-3", [i])
        assert Y.overlaps(other) or (-Y).overlaps(other)
        status("verified", i, count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check(Path(sys.argv[1]), list(map(int, sys.argv[2:])))

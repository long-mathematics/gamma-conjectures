"""A dense check of selected rank-seven columns using the earlier Python transport."""
import argparse
from pathlib import Path

from flint import acb_mat, arb, ctx
from assemble import extract, load, matrix, restore
from geometry import Space
from rays import angles, columns
from spectrum import setup, unpack, cis
from reference import status
import flags45 as f


def check(folder, indices, k=3):
    import json
    ctx.prec, order = {3: (1280, 640), 4: (1810, 1060),
                       5: (1880, 1120), 6: (1570, 900)}[k]
    X = Space(7, k)
    f.N, f.b0 = X.hdim, (X.dim + 1) // 2
    G, L, _ = restore(X, folder)
    g = load(X, folder / f"g7-{k}.arb")
    p = load(X, folder / f"p7-{k}.arb")
    s = min(map(len, X.blocks))
    center, phase = angles(X)
    U, S, C, omega, _ = setup(X, center, phase)
    V, M = unpack(X, S, C, omega, True)
    diag = f.diag(U)
    N = f.N
    assert (acb_mat(X.A) * V).overlaps(V * diag)
    direct = V.solve(f.diag([d - arb(X.dim) / 2 for d in X.h]) * V)
    assert direct.overlaps(M)
    for j in range(X.r * s):
        direct[j, j] = 0
    norm = max(sum(abs(z) for z in row) for row in direct.tolist())
    assert norm < 260
    assert arb("0.37") * (1 + norm / order) < arb("0.5")
    # The old driver uses 80*d and 256*d. Scaling d changes the intermediate
    # point to U[i]+120*exp(i*phase) and preserves the final endpoint at 384.
    status("setup", float(norm))
    for i in indices:
        v, count = f.propagate(i, U, direct, cis(phase) * 3 / 2, order)
        Y = V * v
        M0 = extract(X, G, g, p, Y)
        other = columns(X, folder / f"7-{k}", [i])
        assert M0 == extract(X, G, g, p, other)
        saved = folder / f"seed7-{k}.json"
        if saved.exists():
            assert M0 == matrix(N, [json.loads(saved.read_text())[i]])
        assert Y.overlaps(other) or (-Y).overlaps(other)
        status("verified", i, count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("indices", type=int, nargs="+")
    parser.add_argument("--k", type=int, default=3, choices=(3, 4, 5, 6))
    args = parser.parse_args()
    check(args.folder, args.indices, args.k)

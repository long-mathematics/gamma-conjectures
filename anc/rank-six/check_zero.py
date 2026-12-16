"""Cross-check the missing zero column directly by the analytic integral."""

import json
from pathlib import Path

import verify_lg as lg
from flags45 import acb, acb_mat, ball, ctx, gamma, pack, propagate


def check():
    lg.setup()
    ctx.prec = 1408
    U, V, C, d, cut = lg.spectral()
    assert U[63] == 0 and C[63, 63].contains(0)
    C[63, 63] = 0
    x = acb_mat(64, 1, [V[i, 63] for i in range(64)])
    norm = (x.transpose() * ball(lg.J) * x)[0, 0]
    assert abs(norm) > 0
    z = acb(0, 1) * (-norm).sqrt() if norm.real < 0 else norm.sqrt()
    v, count = propagate(63, U, C, d, 680)
    col = [pack(t / z) for t in (V * v).entries()]
    ctx.prec = 920
    X, G = lg.data()
    g = gamma() * ball(X)
    Q = lg.indices(g, G, d, [col])
    target = lg.S.eye(64)[:, 31]
    assert Q == target or Q == -target
    columns = json.loads(Path("certificate.json").read_text())["columns"]
    assert lg.S.Matrix(columns[cut]) in (Q, -Q)
    print("Zero column", cut + 1, "reference vector 32 up to sign, steps", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check()

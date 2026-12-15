"""Ordinary K-theory comparisons for projective bundles."""

from certify import S, character, desc, full_labels, normalized, weyl
from flag import triangular
from functools import cache
from certify import selection
import numpy as np


@cache
def setup(J):
    labels = [
        w
        for w in full_labels(4)
        if all(i in J or not d for i, d in enumerate(desc(w), 1))
    ]
    T = [character(w) for w in labels]
    mon = sorted({x for t in T for x in t})
    D = np.array([[t.get(x, 0) for t in T] for x in mon], dtype=np.int64)
    assert np.sum(np.abs(D.astype(object))) < 10**6

    def gram(shift):
        C = np.array(
            [
                [
                    weyl(
                        (
                            a - i + shift[0],
                            b - j + shift[1],
                            c - k + shift[2],
                            d - l + shift[3],
                        )
                    )
                    for a, b, c, d in mon
                ]
                for i, j, k, l in mon
            ],
            dtype=np.int64,
        )
        assert (
            max(abs(int(C.min())), abs(int(C.max())))
            * int(np.max(np.abs(D).sum(axis=0))) ** 2
            < 2**63
        )
        return S.Matrix((D.T @ C @ D).tolist())

    H = gram((0, 0, 0, 0))
    X = normalized(H.T, S.eye(len(T)))[:, ::-1]
    G = X.T * H * X
    return labels, X, G, gram


def run(J, k, m, t):
    labels, X, G, gram = setup(J)
    n = len(labels)
    shift = tuple(int(i < k) for i in range(4))
    L = G.inv() * X.T * gram(shift) * X
    assert L.T * G * L == G
    U = S.eye(n)[:, [j for j, w in enumerate(labels[::-1]) if not desc(w)[k - 1]]]
    assert U.cols * m == n
    B = S.Matrix.hstack(*[L**i * U for i in range(t, t + m)])
    rows, cols = triangular(B)
    assert len(rows) == n and B[rows, cols].is_upper
    assert all(abs(x) == 1 for x in B[rows, cols].diagonal())
    E = B.T * G * B
    assert E.is_upper and all(x == 1 for x in E.diagonal())
    print(
        J,
        "forget",
        k,
        "window",
        (t, t + m - 1),
        "pivots",
        len(rows),
        "selection lengths",
        len(selection(rows)),
        len(selection(cols)),
        flush=True,
    )
    setup.cache_clear()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run((1, 3), 1, 3, -1)
    run((1, 4), 1, 4, -1)
    run((3, 4), 4, 2, 0)
    run((1, 3, 4), 4, 2, 0)

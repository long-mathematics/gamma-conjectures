"""Check the middle flag against actual horizontal lifts of the polynomial.

The lift check uses floating point. It is a diagnostic, not a proof.
"""

from central import chain
import numpy as np


def merge(blocks, u, v):
    assert blocks[u].isdisjoint(blocks[v])
    part = blocks[u] | blocks[v]
    for i in part:
        blocks[i] = part


def check(n):
    radial = {i: {i} for i in range(1, n + 1)}
    simple = radial.copy()
    twists = set()
    for j, u, v, a in chain(n):
        merge(radial, u, v)
        merge(simple, n + a, n + a + 1)
        twists.add(a)
        assert radial == simple
    assert twists == set(range(1 - n, 0))


def numerical(n):
    angle = np.pi / (20 * (n - 1))
    xi = np.exp(1j * angle)
    values = -xi * np.exp(2j * np.pi * np.arange(n - 1) / (n - 1))
    rows = list(chain(n))
    assert [j for j, _, _, _ in rows] == list(np.argsort(-values.real))
    radial = {i: {i} for i in range(1, n + 1)}
    horizontal = radial.copy()
    for j, u, v, _ in rows:
        w = np.exp(2j * np.pi * j / (n - 1))
        start = values[j]
        poly = np.zeros(n + 1, dtype=complex)
        poly[0], poly[-2] = xi / (n - 1), -xi * n / (n - 1)
        # Shorten steps near every branch value, including reflected ones.
        offset = 1e-6
        while True:
            poly[-1] = -(start + offset)
            roots = np.roots(poly)
            if offset == 1e-6:
                pair = roots[np.argsort(abs(roots - w))[:2]]
            else:
                dist = abs(roots[:, None] - pair)
                idx = np.argmin(dist, axis=0)
                assert idx[0] != idx[1]
                d = np.sort(dist, axis=0)
                assert np.all(d[0] < 0.25 * d[1])
                pair = roots[idx]
            if offset >= 1e5:
                break
            offset += 0.05 * min(abs(start + offset - values))
        sectors = (n * np.angle(pair) + angle) / (2 * np.pi)
        assert np.max(abs(sectors - np.rint(sectors))) < 0.01
        ends = [1 + (-round(k)) % n for k in sectors]
        merge(horizontal, *ends)
        merge(radial, u, v)
        assert horizontal == radial, (n, j, ends, u, v)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for n in range(3, 101):
        check(n)
    print("PASS exact prefix and permutation checks, ranks 3-100", flush=True)
    for n in range(3, 17):
        numerical(n)
    print("PASS numerical horizontal lift prefixes, ranks 3-16")

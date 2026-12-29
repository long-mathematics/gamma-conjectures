"""Exact replay of the rank-seven comparisons. Only python-flint is required."""
import json
from pathlib import Path

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent


def read(n, cols, width):
    assert len(cols) == width
    a = fmpz_mat(n, width)
    for j, col in enumerate(cols):
        for label, entry in col.items():
            i = int(label)
            assert str(i) == label and 1 <= i <= n
            assert type(entry) is int and entry
            a[i-1, j] = entry
    return a


def unitriangular(g):
    n = g.nrows()
    assert g.ncols() == n and g.is_upper_triangular()
    assert all(g[i, i] == 1 for i in range(n))


def letters(runs, n):
    for first, last in runs:
        assert type(first) is type(last) is int
        assert -n < last <= first < n and last * first > 0
        yield from range(first, last-1, -1)


def backwards(G, T, word):
    """Undo the word on T. Maintain the columns of Y and GY in parallel."""
    n = G.nrows()
    def arrays(a):
        return [[int(z) for z in row] for row in a.transpose().tolist()]
    v = arrays(T)
    gv = arrays(G * T)
    for t in reversed(word):
        j = abs(t)
        i = j-1
        pairing = sum(a*b for a, b in zip(v[i], gv[j]))
        for y in [v, gv]:
            a, b = y[i], y[j]
            if t > 0:
                y[i], y[j] = [u - pairing*w for u, w in zip(b, a)], a
            else:
                y[i], y[j] = b, [u - pairing*w for u, w in zip(a, b)]
    signs = [row[i] for i, row in enumerate(v)]
    assert all(abs(s) == 1 for s in signs)
    for i, row in enumerate(v):
        assert all(not x for j, x in enumerate(row) if j != i)
        assert all(x == signs[i] * G[j, i] for j, x in enumerate(gv[i]))
    return signs


def check(k, n, dim, s, m, p, cut, moves):
    record = json.loads((HERE / f"ig{k}.json").read_text())
    assert (record["n"], record["k"], record["first_twist"], record["cut"]) == (7, k, p, cut)
    r = 15-k
    assert r*s+m == n and 0 <= cut <= r*s
    G = read(n, record["euler"], n)
    L = read(n, record["twist"], n)
    D = read(n, record["seed"], s)
    Z = read(n, record["center"], m)
    unitriangular(G)
    assert L.transpose() * G * L == G
    inv = L.inv(integer=True)
    assert (-1)**dim * G * (inv**r) == G.transpose()
    assert p <= 0
    block = inv**(-p) * D
    cols = []
    for j in range(r):
        cols.extend(block.transpose().tolist())
        if j+1 < r:
            block = L * block
    T = fmpz_mat(cols[:cut] + Z.transpose().tolist() + cols[cut:]).transpose()
    unitriangular(T.transpose() * G * T)
    assert abs(T.det()) == 1
    E = Z.transpose() * G * Z
    # With E=I every square-one integral vector is a signed coordinate vector.
    assert E.is_one()
    word = list(letters(record["runs"], n))
    assert len(word) == record["length"] == moves
    signs = backwards(G, T, word)
    print(f"IG({k},14)  exterior {r*s}  central {m}  moves {moves}  "
          f"matched {n}  negative {signs.count(-1)}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check(3, 280, 30, 23, 4, -6, 260, 50422)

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


def finite_orbit(E, expected):
    """Check the entire signed orbit in a small positive definite complement."""
    from itertools import product
    from math import isqrt

    n = E.nrows()
    B = E + E.transpose()
    indices = list(range(n))

    def minor(I):
        return int(fmpz_mat([[B[i, j] for j in I] for i in I]).det())

    assert all(minor(indices[:i+1]) > 0 for i in indices)
    # In the B-metric, x_i^2 <= (B^-1)_ii (x^T B x).
    ranges = []
    for i in indices:
        m = isqrt(2 * minor(indices[:i] + indices[i+1:]) // minor(indices))
        ranges.append(range(-m, m+1))

    def sign(x):
        return next((t for t in x if t), 0) > 0

    def rep(x):
        return x if sign(x) else tuple(-a for a in x)

    form = [[int(E[i, j]) for j in indices] for i in indices]

    def pair(x, y):
        return sum(a * form[i][j] * b for i, a in enumerate(x) if a
                   for j, b in enumerate(y) if b)

    roots = [x for x in product(*ranges) if sign(x) and pair(x, x) == 1]
    pos = {x: i for i, x in enumerate(roots)}
    choices = set(range(len(roots)))
    after = [{j for j in choices if pair(roots[j], x) == 0} for x in roots]

    def extend(seq, remaining):
        if len(seq) == n:
            yield seq
        for i in remaining:
            yield from extend(seq + (i,), remaining & after[i])

    lists = set(extend((), choices))
    first = tuple(pos[tuple(int(i == j) for j in indices)] for i in indices)
    moves = {}
    for i, x in enumerate(roots):
        for j in after[i]:
            y = roots[j]
            a = pair(x, y)
            moves[i, j] = pos[rep(tuple(t-a*u for t, u in zip(x, y)))]

    seen, todo = {first}, [first]
    while todo:
        w = todo.pop()
        for p in range(n-1):
            i, j = w[p:p+2]
            step = w[:p] + (j, moves[i, j]) + w[p+2:]
            if step not in seen:
                todo.append(step)
                seen.add(step)
    assert seen == lists
    assert (minor(indices), len(roots), len(seen)) == expected
    print(f"central determinant {minor(indices)}  roots modulo sign {len(roots)}  "
          f"lists in one orbit {len(seen)}")


def elliptic(E, change, arms=(1, 2, 5)):
    """Integral congruence with a two-center tubular Euler form."""
    assert arms in ((1, 2, 5), (1, 3, 3), (2, 2, 2))
    r = sum(arms)
    n = r+2
    assert len(change) == n and all(len(row) == n for row in change)
    assert all(type(x) is int for row in change for x in row)
    P = fmpz_mat(change)
    assert abs(P.det()) == 1
    star = fmpz_mat(n, n)
    for i in range(n):
        star[i, i] = 1
    start = 0
    for size in arms:
        star[start, r] = star[start, r+1] = -1
        for i in range(start, start+size-1):
            star[i, i+1] = -1
        start += size
    star[r, r+1] = 2
    assert P.transpose() * E * P == star
    assert E.det() == 1 and (E+E.transpose()).rank() == r
    print(f"central Euler determinant 1  symmetric rank {r}  integral elliptic E{r} form")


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
    if k == 4:
        elliptic(E, record["tubular_change"])
    elif k == 6:
        finite_orbit(E, (40, 13, 26250))
    else:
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
    check(4, 560, 34, 50, 10, -5, 550, 173365)
    check(5, 672, 35, 67, 2, -5, 613, 286166)
    check(6, 448, 33, 49, 7, -4, 399, 130161)

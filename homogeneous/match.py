"""Check the ordered subspaces and mutations using only the Python standard library."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def columns(n, data):
    assert len(data) == n
    out = []
    for col in data:
        v = [0]*n
        for row, a in col.items():
            i = int(row)
            assert str(i) == row and 1 <= i <= n and type(a) is int and a
            v[i-1] = a
        out.append(v)
    return out


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def multiply(g, x):
    return [[dot(row, col) for row in zip(*g)] for col in x]


def sorting(g, basis, order):
    """Select each label by moving it left and mutating the intervening entries."""
    y = [list(x) for x in basis]
    gy = multiply(g, y)
    positions = list(range(len(y)))
    count = 0
    for i, a in enumerate(order):
        j = positions.index(a)
        assert j >= i
        while j > i:
            c = dot(y[j-1], gy[j])
            for z in [y, gy]:
                prev, cur = z[j-1], z[j]
                z[j-1], z[j] = cur, [x-c*t for x, t in zip(prev, cur)]
            positions[j-1], positions[j] = positions[j], positions[j-1]
            j -= 1
            count += 1
    assert positions == order and gy == multiply(g, y)
    return y, count


def compare(g, z):
    n = len(g)
    assert len(z) == n
    I = [[int(i == j) for j in range(n)] for i in range(n)]
    for basis in [I, z]:
        y = multiply(g, basis)
        for i in range(n):
            assert all(dot(basis[i], y[j]) == int(i == j) for j in range(i+1))
    rows, indices = [], []
    available = set(range(n))
    while available:
        last = len(available)
        for i, v in enumerate(z):
            nz = [j for j in available if v[j]]
            if len(nz) == 1 and abs(v[nz[0]]) == 1:
                rows.append(nz[0])
                indices.append(i)
                available.remove(nz[0])
        assert len(available) < last
    assert sorted(indices) == list(range(n))
    a, s = sorting(g, I, rows)
    b, t = sorting(g, z, indices)
    for u, v in zip(a, b):
        assert u == v or u == [-x for x in v]
    return s, t


def check(name, n):
    data = json.loads((HERE/(name+'.json')).read_text())
    g = columns(n, data['euler'])
    z = columns(n, data['columns'])
    s, t = compare(g, z)
    print(name, 'columns', n, 'reference moves', s, 'analytic moves', t, 'total', s+t)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    check('E6P1', 27)
    check('E6P6', 27)
    check('E7P7', 56)

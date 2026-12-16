"""Enumerate semiorthonormal lists using rational LDL decomposition."""

from collections import deque

import sympy as S


def representative(v):
    return tuple(v if next(x for x in v if x) > 0 else -v)


def roots(euler):
    lower, diagonal = (euler + euler.T).LDLdecomposition(hermitian=False)
    assert min(diagonal.diagonal()) > 0
    out = []

    def descend(tail, used):
        i = euler.rows - len(tail) - 1
        if i < 0:
            if used == 2 and next(x for x in tail if x) > 0:
                out.append(tail)
            return
        y = sum(x * z for x, z in zip(tail, lower[i + 1 :, i]))
        b = S.floor(-y)
        for j, step in ((b, -1), (b + 1, 1)):
            while (cost := used + diagonal[i, i] * (j + y) ** 2) <= 2:
                descend([j] + tail, cost)
                j += step

    descend([], S.Integer(0))
    return S.Matrix(out).T


def verify_orbit(euler):
    m = euler.rows
    v = roots(euler)
    g = v.T * euler * v
    assert all(x == 1 for x in g.diagonal())
    indices = {tuple(v[:, i]): i for i in range(v.cols)}
    allowed = [{j for j in range(v.cols) if not g[j, i]} for i in range(v.cols)]

    def extend(prefix, candidates):
        if len(prefix) == m:
            yield prefix
            return
        for i in candidates:
            yield from extend(prefix + (i,), candidates & allowed[i])

    lists = set(extend((), set(range(v.cols))))
    move = {
        (i, j): indices[representative(v[:, i] - g[i, j] * v[:, j])]
        for i in range(v.cols)
        for j in allowed[i]
    }
    start = tuple(indices[row] for row in map(tuple, S.eye(m).tolist()))
    queue = deque([start])
    seen = {start}
    while queue:
        a = queue.popleft()
        for p in range(m - 1):
            i, j = a[p : p + 2]
            b = a[:p] + (j, move[i, j]) + a[p + 2 :]
            if b not in seen:
                seen.add(b)
                queue.append(b)
    assert seen == lists
    print(
        f"Central rank {m}  roots modulo sign {v.cols}  lists in one orbit {len(seen)}"
    )

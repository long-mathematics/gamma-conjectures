"""Direct finite root and radical tests for all three elliptic E forms."""
from collections import Counter
from itertools import product
from math import gcd, lcm

import sympy as s


def check(arms, number, det):
    p = [l+1 for l in arms]
    h = lcm(*p)
    assert sum(h//q for q in p) == h and p[-1] == h
    r = sum(arms)
    n = r+2
    I = s.eye(n)
    E = s.eye(n)
    start = 0
    mark, residues = [], []
    for q in p:
        E[start, r] = E[start, r+1] = -1
        for i in range(start, start+q-2):
            E[i, i+1] = -1
        step = h//q
        mark.extend((q-j)*step for j in range(1, q))
        residues.extend([(q-1)*step]+[-step]*(q-2))
        start += q-1
    E[r, r+1] = 2
    B = E+E.T
    R = (I[:, r+1]-I[:, r]).row_join(s.Matrix(mark+[h, 0]))
    U = I[:, list(range(r-1))+[r]]
    assert abs(U.row_join(R).det()) == 1
    assert B*R == s.zeros(n, 2)
    assert R.T*E == s.Matrix([[0]*r+[-1, -1], residues+[-h, 0]])
    assert R.T*E*R == s.Matrix([[0, -h], [h, 0]])
    Q = U.T*B*U
    assert all(Q[:i, :i].det() > 0 for i in range(1, r+1)) and Q.det() == det

    C = I
    for i in range(n):
        C = C*(I-I[:, i]*B[i, :])
    assert C == -E.inv()*E.T and C.det() == (-1)**n
    assert (I-C).rank() == r and R.T*E*(I-C) == s.zeros(2, n)
    assert C**h == I and all(C**k != I for k in range(1, h))
    vertices = [tuple(s.eye(r)[:, i]) for i in range(r)]
    roots, todo = set(vertices), vertices.copy()
    while todo:
        x = todo.pop()
        for i in range(r):
            y = list(x)
            y[i] -= sum(int(Q[i, j])*x[j] for j in range(r))
            v = tuple(y)
            if v not in roots:
                roots.add(v)
                todo.append(v)
    assert len(roots) == number
    V = U*s.Matrix(sorted(roots)).T
    assert all(z == 2 for z in (V.T*B*V).diagonal())
    counts = Counter((int(i % h), int(j % h)) for i, j in (R.T*E*V).T.tolist())
    assert set(counts) == set(product(range(h), repeat=2))-{(0, 0)}
    print('E', r, 'rank', n, 'finite det', det, 'order', h, 'roots', len(roots),
          'occupied', len(counts), 'zero', counts[0, 0])
    print('gcd and multiplicity', sorted(Counter(
        (gcd(i, j, h), m) for (i, j), m in counts.items()).items()))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    check((2, 2, 2), 72, 3)
    check((1, 3, 3), 126, 2)
    check((1, 2, 5), 240, 1)

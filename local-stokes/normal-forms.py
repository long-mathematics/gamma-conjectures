"""Verify integral normal forms in the nonnegative exterior-power cases."""

from itertools import combinations
import sympy as s

# Each matrix lists the ambient coordinates in rows and the new basis in columns.
changes = {
    (2, 2): [
        [0, 0, -1, 0, 1, 1],
        [0, 0, -1, 0, 0, 1],
        [-1, 0, -1, 0, 1, 1],
        [0, 1, 1, 0, -1, -1],
        [0, 0, -1, 1, 0, 0],
        [0, 0, -1, 0, 1, 0],
    ],
    (2, 3): [
        [1, 1, 0, 1, 0, 0, 0, 0, 0, 2],
        [1, 1, 0, 2, -1, 0, 0, -1, 0, 2],
        [0, 0, 0, 0, 0, 0, 0, 0, 1, 2],
        [1, 1, 0, 2, -1, 0, 0, 0, 0, 2],
        [1, 1, 0, 2, 0, -1, -1, 0, 0, 2],
        [-1, -1, 0, 0, 0, 0, 0, 0, 0, -1],
        [0, 1, 0, 1, 0, 0, -1, 0, 0, 1],
        [-1, -1, 0, -2, 0, 1, 0, 1, 0, -2],
        [-1, 0, 0, -1, 0, 0, 1, 0, 0, -1],
        [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    ],
    (3, 2): [
        [1, 2, -1, 2, 0, -1, 0, 0, 0, 2],
        [0, 0, 0, -1, 1, 0, 0, 0, 0, 0],
        [0, 1, -1, 1, 0, -1, 0, 0, 1, 2],
        [-1, -1, 0, -1, 0, 1, 0, 0, 0, -1],
        [0, -1, 0, -1, 0, 0, 0, 0, 0, -1],
        [0, 0, 0, 1, 0, -1, 0, 0, 0, 0],
        [1, 1, -1, 1, 0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0, -1, 1, 0, 0],
        [0, -1, 1, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    ],
}


def path(d, h):
    order = sorted(range(d + h), key=lambda x: x % 2)
    L = s.Matrix(
        [
            [int(i == j) - int(i < j and abs(a - b) == 1) for j, b in enumerate(order)]
            for i, a in enumerate(order)
        ]
    )
    subsets = list(combinations(range(d + h), d))
    return s.Matrix([[L.extract(I, J).det() for J in subsets] for I in subsets])


def star(arms, centres):
    b = sum(arms)
    T = s.eye(b + centres)
    i = 0
    for m in arms:
        for k in range(centres):
            T[i, b + k] = -1
        for j in range(i, i + m - 1):
            T[j, j + 1] = -1
        i += m
    if centres == 2:
        T[b, b + 1] = 2
    return T


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for (d, h), matrix in changes.items():
        P = s.Matrix(matrix)
        S = path(d, h)
        T = star([1, 1, 3], 1) if d + h == 4 else star([1, 2, 5], 2)
        assert abs(P.det()) == 1 and P.T * S * P == T
        B = T + T.T
        U = s.eye(T.rows)
        for i in range(T.rows):
            U = U * (s.eye(T.rows) - s.eye(T.rows)[:, i] * B[i, :])
        assert U == -T.inv() * T.T
        if T.rows == 10:
            a = s.Matrix([0] * 8 + [-1, 1])
            b = s.Matrix([3, 4, 2, 5, 4, 3, 2, 1, 6, 0])
            assert B * a == B * b == s.zeros(10, 1) and B.rank() == 8
            I = [0, 1, 2, 3, 4, 5, 6, 8]
            assert B.extract(I, I).det() == 1 and abs((a.T * T * b)[0]) == 6
        print(
            f"d={d} h={h} det(change)={P.det()} symmetric rank={B.rank()} form={('D6' if T.rows == 6 else 'elliptic E8')}"
        )

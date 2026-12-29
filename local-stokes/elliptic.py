"""Direct checks on the elliptic rank ten matrix, including radical residues."""
from collections import Counter
from itertools import product
from math import gcd
import sympy as s


def run():
    I = s.eye(10)
    E = s.eye(10)
    for i, j in [(1, 2), (3, 4), (4, 5), (5, 6), (6, 7)]:
        E[i, j] = -1
    for start in (0, 1, 3):
        for centre in (8, 9):
            E[start, centre] = -1
    E[8, 9] = 2
    B = E + E.T
    a = I[:, 9] - I[:, 8]
    b = s.Matrix([3, 4, 2, 5, 4, 3, 2, 1, 6, 0])
    R = a.row_join(b)
    U = I[:, [0, 1, 2, 3, 4, 5, 6, 8]]
    assert abs(U.row_join(R).det()) == 1 and B*R == s.zeros(10, 2)
    assert R.T*E == s.Matrix([[0]*8+[-1, -1], [3, 4, -2, 5, -1, -1, -1, -1, -6, 0]])
    J = R.T*E*R
    assert J == s.Matrix([[0, -6], [6, 0]])
    C = I
    for i in range(10):
        C = C*(I - I[:, i]*B[i, :])
    assert C == -E.inv()*E.T and C.det() == 1
    assert (I-C).rank() == 8 and R.T*E*(I-C) == s.zeros(2, 10)
    assert C**6 == I and C**3 != I and C**2 != I
    print("radical primitive, alternating elementary divisor 6, Coxeter rank(I-C) 8, order 6")

    Q = U.T*B*U
    assert Q.det() == 1 and all(Q[:i, :i].det() > 0 for i in range(1, 9))
    # Grow by reflections in the finite simple roots, checking the norm below.
    basis = [tuple(s.eye(8)[:, i]) for i in range(8)]
    roots = set(basis)
    todo = basis.copy()
    while todo:
        x = todo.pop()
        for i in range(8):
            y = list(x)
            y[i] -= sum(int(Q[i, j])*x[j] for j in range(8))
            v = tuple(y)
            if v not in roots:
                roots.add(v)
                todo.append(v)
    assert len(roots) == 240
    V = U*s.Matrix(sorted(roots)).T
    assert all(z == 2 for z in (V.T*B*V).diagonal())
    P = R.T*E*V
    counts = Counter((int(i % 6), int(j % 6)) for i, j in P.T.tolist())
    assert set(counts) == set(product(range(6), repeat=2)) - {(0, 0)}
    # Choice of a different integral lift does not change these residues.
    print("finite roots", len(roots), "occupied nonzero residues", len(counts),
          "zero residue", counts[0, 0])
    print("frequencies by residue gcd", sorted(Counter(
        (gcd(i, j, 6), h) for (i, j), h in counts.items()).items()))

    # The symmetric matrix does not determine integral generation.
    W = s.eye(10)
    W[:, 9] = I[:, 8] + 5*a
    assert W.T*B*W == B and W.det() == 5 and W.T*E*W != E
    print("negative control, same symmetric matrix, index 5, Euler form changed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()

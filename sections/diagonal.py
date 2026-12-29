"""Check the primitive residue block at the Schubert divisor in Picard rank one."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "homogeneous"))
from rootdata import Quotient


def all_reached(matrix):
    n = matrix.nrows()
    todo = [0]
    done = set()
    while todo:
        i = todo.pop()
        if i in done:
            continue
        done.add(i)
        todo.extend(j for j in range(n) if matrix[i, j] > 0 and j not in done)
    return len(done) == n


def check(label):
    X = Quotient(label[0], int(label[1]), int(label[2:]))
    r = X.r
    assert r >= 2 and X.dim+1 >= r
    assert X.h[1:3] == [1, 2] or X.dim == 1
    assert X.blocks[0][0] == 0 and X.blocks[1][0] == 1
    blocks = []
    for p in range(r):
        M = X.Ar[p]
        for j in range(1, r):
            M = X.Ar[(p+j) % r]*M
        D = M/(r**r)
        assert D*(r**r) == M
        blocks.append(D)
    g = int(blocks[0][0, 0])
    assert g > 0
    interior = 0
    for indices, M in zip(X.blocks, blocks):
        for i, v in enumerate(indices):
            if 0 < X.h[v] < X.dim and M[i, i] < 2*g:
                interior += 1
            M[i, i] -= g
        assert min(M.entries()) >= 0
        assert all_reached(M) and all_reached(M.transpose())
    a = int(blocks[1][0, 0])
    if X.dim >= r:
        assert a >= g and (X.dim == r or blocks[1].nrows() >= 2)
    else:
        assert all(M.is_zero() for M in blocks) and g == 1
    print(X.name, X.dim, r, X.hdim, g, a, blocks[1].nrows(), interior)
    return interior


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    labels = ["A11", "A41", "A32", "A42", "A52", "A74", "A83"]
    labels += [t+"5"+str(i) for t in "BC" for i in range(1, 6)]
    labels += ["D6"+str(i) for i in range(1, 7)]
    labels += ["G21", "G22", "F41", "F42", "F43", "F44", "E61", "E62",
               "E63", "E64", "E71", "E72", "E76", "E77", "E88"]
    print("space dim index rank g a size-of-divisor-block interior-below-2g")
    failures = [check(label) for label in labels]
    assert failures[labels.index("A52")] == 4
    print(len(labels), "tests,", sum(bool(x) for x in failures),
          "with an interior diagonal below 2g")

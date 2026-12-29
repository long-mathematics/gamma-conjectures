"""Check the signed-box models underlying the opposite-ray comparison."""
from itertools import combinations, product
from flint import fmpz_mat
from sweep import Fan, recurse


def model(kind, N):
    # Variables start with the p paired coordinates x. The models with
    # two equations continue with z,x0,y1,y2, the others just with x0.
    coupled = kind in ("A", "B")
    p = N-int(kind == "A")
    n = p+2*coupled
    mat = [[1]*p+[1]]
    if coupled:
        mat = [[1]*p+[int(kind == "A"), 1, 0, 0],
               [1]*p+[int(kind == "B"), 0, -1, -1]]
    k = len(mat[0])
    lower = set(range(p+int(coupled)))
    if kind == "D":
        lower.add(p)
    paired = sorted(lower)
    independent = list(range(p))+([p, p+2] if coupled else [])
    unit = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    cols = unit[:p]
    if coupled:
        x0 = tuple([-1]*p+[-int(kind == "A"), 0])
        y2 = tuple([1]*p+[int(kind == "B"), -1])
        cols.extend([unit[p], x0, unit[-1], y2])
    else:
        cols.append((-1,)*p)
    assert (fmpz_mat(mat)*fmpz_mat(cols)).is_zero()
    B = cols+[tuple(-x for x in cols[j]) for j in paired]

    # Enumerate all choices of free entries and signs, including
    # inequality tests on the solved entries to detect excess tightness.
    points = set()
    for free in combinations(range(k), len(mat)):
        A = fmpz_mat([[r[i] for i in free] for r in mat])
        if not A.det():
            continue
        assert abs(A.det()) == 1
        D = A.inv(integer=True)
        if (A*D)[0, 0] < 0:
            D = -D
        inverse = [list(map(int, row)) for row in D.tolist()]
        fixed = [i for i in range(k) if i not in free]
        for signs in product(*[(-1, 1) if i in lower else (1,) for i in fixed]):
            vec = [0]*k
            for i, s in zip(fixed, signs):
                vec[i] = s
            right = [-sum(a*b for a, b in zip(r, vec)) for r in mat]
            for i, row in zip(free, inverse):
                vec[i] = sum(a*b for a, b in zip(row, right))
            if any(vec[i] > 1 or (i in lower and vec[i] < -1) for i in free):
                continue
            assert all(vec[i] < 1 and (i not in lower or vec[i] > -1) for i in free)
            pt = tuple(-vec[i] for i in independent)
            assert pt not in points
            points.add(pt)
    X = Fan([n, N, B, sorted(points)])
    stages = 0
    if coupled:
        # Check the specific sequence in (59), after quotient by the
        # normals of the already fixed negative endpoints.
        U = set()
        for t in range(p//2):
            seen = set()
            for f, data in zip(X.faces, X.maps):
                if not U.issubset(f):
                    continue
                if t in f:
                    seen.add(1)
                elif k+t in f:
                    seen.add(-1)
                else:
                    row = {i: a for i, a in zip(f, data[t]) if i not in U and a}
                    assert all(abs(a) == 1 for a in row.values())
                    assert sum(row.values()) == -t
                    support = {i if i < k else paired[i-k] for i in row}
                    assert support & set(range(p)) == set(range(t+1, p))
                    first = {p+1} | ({p} if kind == "A" else set())
                    second = {p+2, p+3} | ({p} if kind == "B" else set())
                    assert support-set(range(p)) in (first, second)
            assert seen == {1, -1}
            U.add(k+t)
            stages += 1
    # Also run the general verification, free to make other choices.
    answer = recurse(X)
    assert answer is not None
    print(kind, N, "dimension", n, "vertices", len(points),
          "prescribed stages", stages, "recursive operations", *answer)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for N in (2, 4, 6, 8):
        for kind in "DPAB":
            if kind != "A" or N >= 4:
                model(kind, N)

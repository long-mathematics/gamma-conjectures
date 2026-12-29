"""Integer and rational certificates for the coupling argument on maximal quotients."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys

from flint import fmpz_mat
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "homogeneous"))
from rootdata import Quotient, cartan, positive


def e_types():
    for n in (6, 7, 8):
        C = cartan("E", n)
        roots = [x for x, _ in positive(C)]
        row = []
        for i in range(n):
            tangent = [x for x in roots if x[i]]
            K = sum(sum(a*b for a, b in zip(C[i], x)) for x in tangent)
            S = sum(x[i] for x in tangent)
            h = sum(x[i] == 1 for x in tangent)
            assert K*(S-K+1) >= 3*S and h-K+2 >= 4
            row.append((K, S, h))
        print("E"+str(n), "index, sum, grade one", *row)


def residue(X, j):
    R = X.Ar[j]
    for i in range(1, X.r):
        R = X.Ar[(j+i) % X.r]*R
    M = R/(X.r**X.r)
    assert M*X.r**X.r == R
    return M


def small(label):
    X = Quotient(label[0], int(label[1]), int(label[2]))
    M = residue(X, 1)
    r = X.r
    g = int(residue(X, 0)[0, 0])
    sigma = int(M[0, 0])
    assert g > 0 and r*sigma >= 2*(r+1)*g
    if label == "A42":
        assert g == 3 and list(M.charpoly()) == [-1, -11, 1]
        print(label, "g 3, divisor characteristic polynomial", M.charpoly())
        return
    # A rational subeigenvector suffices for the required lower bound.
    y = fmpz_mat([[1]]*M.nrows())
    for j in range(50):
        z = M*y
        lower = min(Q(int(a), int(b)) for a, b in zip(z.entries(), y.entries()))
        if lower >= max(16, 4*g):
            break
        y = z
    assert lower >= max(16, 4*g)
    print(label, "K", r, "g", g, "sigma", sigma, "A at least", lower)


def shared():
    # Gr(2,5) with only unit degrees. Use A>11.
    n = 0
    lower = []
    for h in range(2, 5):
        for g in range(h+1):
            m = h+2*g+int(g == 1)
            P = 3*(m+1)

            def factor(d):
                x = Q(d*1000+isqrt((d*d+4*d*P)*10**6), 2000)
                assert x*x <= d*(x+P)
                return 1+x/P

            L = Q(11, 3)*factor(1)**(h-g)*factor(16)**g
            assert L > m+1
            lower.append(L/(m+1))
            n += 1
    assert min(lower) > Q(9, 5)
    print("Gr(2,5) shared tests", n, "all ratios above 9/5")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    e_types()
    for case in ("A42", "A52", "A53", "A62", "A63", "B32", "D55", "C32",
                 "C33", "C43", "C44", "C55", "F41", "F42", "F43", "F44", "G22"):
        small(case)
    shared()

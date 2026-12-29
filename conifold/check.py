"""Exact fixtures for the period, Hilbert denominator and regularized row formulas."""
from fractions import Fraction
from math import factorial, prod
from itertools import product


def weights(dims, degrees):
    # One translation condition overall, including for a product.
    w = [j for n, l in zip(dims, degrees) for j in range(1, l+1)
         for _ in range(n+1)]
    w.remove(1)
    return w


def hilbert_value(d, w, relations):
    """Evaluate prod[2..d](1-t^j) times the model Hilbert series at one."""
    assert len(w) - len(relations) == d-1
    num = list(range(2, d+1)) + list(relations)
    for k in range(1, max(num+w)+1):
        count = sum(j % k == 0 for j in num) - sum(j % k == 0 for j in w)
        assert count >= 0
        if k == 1:
            assert count == 0
    a, b = divmod(prod(num), prod(w))
    assert not b and a > 0
    return a


def projective_products():
    count = 0
    for dims in ((1,), (2,), (5,), (1, 1), (1, 3), (2, 2), (1, 1, 2)):
        for degrees in product(range(7), repeat=len(dims)):
            if not any(degrees):
                continue
            d = sum((n+1)*l for n, l in zip(dims, degrees))
            w = weights(dims, degrees)
            for k in range(2, max(w)+2):
                assert sum(j % k == 0 for j in w) <= d//k
            p = hilbert_value(d, w, ())
            assert p * prod(factorial(l)**(n+1) for n, l in zip(dims, degrees)) == factorial(d)
            count += 1
    return count


def complete_intersections():
    count = 0
    for n, equations in [(3, [2]), (4, [3]), (5, [2, 2]), (6, [2, 3]), (8, [2, 2, 3])]:
        r = n+1-sum(equations)
        assert r >= 2
        for l in range(1, 15):
            d = r*l
            eq = [j for m in equations for j in range(1, l*m+1)]
            p = hilbert_value(d, weights([n], [l]), eq)
            assert p * factorial(l)**(n+1) == factorial(d) * prod(factorial(l*m) for m in equations)
            count += 1
    return count


def regularized_rows():
    """A=(n+1) H star on P^n, in increasing codimension."""
    count = 0
    for n in range(1, 10):
        r = n+1
        b = [Fraction(1)] + [Fraction(0)] * n
        for j in range(1, 20*r+1):
            b = [j*r*b[(i+1) % r] / (j+i) for i in range(r)]
            expected = Fraction(factorial(j), factorial(j//r)**r) if j % r == 0 else 0
            assert b[0] == expected
            count += 1
    return count


def toric(n, d):
    p = 2*n+1
    return sum(factorial(d) // (factorial(a)**(n+1)*factorial(b)*factorial(b-n*a))
               for a in range(d % 2, d//p+1, 2) for b in [(d-a)//2])


def gluing():
    # X_n from ../discrete. The ample anticanonical bundle is very ample here.
    count = 0
    for n in range(1, 9):
        a = [toric(n, d) for d in range(121)]
        for d in range(1, 91):
            for c in range(1, 31):
                if not a[d] or not a[c]:
                    continue
                assert (a[d+c] * factorial(d) * (d+c)**c
                        >= factorial(d+c) * a[d])
                count += 1
    return count


def weighted_products():
    """Use both divisor parameters, including sign and reciprocal weights."""
    count = 0
    for r, s in [(2, 2), (2, 3), (3, 4), (4, 6)]:
        for q, u in [(Fraction(1), Fraction(1)), (Fraction(2, 3), Fraction(7, 2)),
                     (Fraction(-4, 5), Fraction(1, 7)), (Fraction(1), Fraction(-1))]:
            b = {(i, j): Fraction(int(i == j == 0))
                 for i in range(r) for j in range(s)}
            for k in range(1, 81):
                b = {(i, j): k*(
                        r*b[(i+1) % r, j]*(q if i+1 == r else 1)
                        + s*b[i, (j+1) % s]*(u if j+1 == s else 1))/(k+i+j)
                     for i, j in b}
                closed = sum(factorial(k)*q**a*u**l
                             / (factorial(a)**r*factorial(l)**s)
                             for a in range(k//r+1) if (k-r*a) % s == 0
                             for l in [(k-r*a)//s])
                assert closed == b[0, 0]
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print("Projective spaces and products, degree tuples", projective_products())
    print("Complete intersections, Hilbert comparisons", complete_intersections())
    print("Projective spaces, row steps", regularized_rows())
    print("Toric bundles, supported gluing pairs", gluing())
    print("Weighted products, row steps", weighted_products())

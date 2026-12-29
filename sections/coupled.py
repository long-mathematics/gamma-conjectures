"""Isolate the candidate shifted spectra directly, without row or angle estimates."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import factorial

from flint import acb, arb, ctx, fmpz_poly
from factors import Quotient, residue


@cache
def data(label):
    X = Quotient(label[0], int(label[1]), int(label[2]))
    g = int(residue(X, 0)[0, 0])
    return X.r, X.dim, g, residue(X, 1).charpoly()


@cache
def roots(label, m, d):
    K, _, g, p = data(label)
    assert m >= 2 and (m-1) % d == 0 and m <= K
    # A repeated mixed row of degree d contributes a factor
    # d^(m-1) when both entries in the row are d.
    scale = d**(m-1)
    f = fmpz_poly([p[i//m]*scale**(p.degree()-i//m) if i % m == 0 else 0
                   for i in range(m*p.degree()+1)])
    a = [z for z, _ in f.complex_roots() if not z.is_zero()]
    assert a and all(abs(z) > 0 for z in a)
    r = max([z.real for z in a if z.imag.is_zero() and z.real > 0],
            key=lambda x: float(x))
    assert len([z for z in a if not abs(z) < r]) == m
    return [acb(0)]+a, r, g*factorial(d)**((m-1)//d)


def check(left, right, m, d):
    a, p, c = roots(left, m, d)
    b, q, e = roots(right, m, d)
    T = (p+q)**m-c-e
    assert T > c+e
    counts = Counter()
    for x in a:
        for y in b:
            u = (x+y)**m-c-e
            if abs(u) < T:
                counts["strict"] += 1
            else:
                assert u.overlaps(acb(T)) and abs(u-T) < arb("1e-40")*T
                counts["overlap"] += 1
            if not (x**m).imag.contains(0) or not (y**m).imag.contains(0):
                counts["nonreal"] += 1
    # The m common rotations of the positive pair are exact ties by algebra.
    assert counts["overlap"] == m
    counts["tests"] += 1
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    ctx.prec = 280
    flags = ("A42", "A52", "G22", "B43", "C43", "C33", "D55",
             "F42", "F43", "E61", "E62", "E63")
    totals = Counter()
    for d in (1, 2, 3):
        counts = Counter()
        for a, b in combinations_with_replacement(flags, 2):
            K, L = data(a)[0], data(b)[0]
            for m in range(1+d, min(K, L)+1, d):
                counts.update(check(a, b, m, d))
        for a in flags:
            for m in range(1+d, min(data(a)[0], 10)+1, d):
                counts.update(check(a, "A"+str(m-1)+"1", m, d))
        print("mixed degree", d, sorted(counts.items()), flush=True)
        totals.update(counts)
    print("total", sorted(totals.items()))

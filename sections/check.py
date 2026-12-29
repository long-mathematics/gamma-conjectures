"""Independent checks of the degree vectors and of the degree-one correction."""

from collections import Counter
from fractions import Fraction
from math import factorial


def word(n, cuts):
    """Find by adjacent swaps the leftmost inversion relative to the target."""
    limits = [0] + cuts + [n]
    target = [a for left, right in reversed(list(zip(limits, limits[1:])))
              for a in range(left + 1, right + 1)]
    perm = list(range(1, n + 1))
    letters = []
    while perm != target:
        i = next(j for j in range(n - 1)
                 if target.index(perm[j]) > target.index(perm[j + 1]))
        u = perm[i + 1]
        k = u - (i + 1)
        color = next(j for j, p in enumerate(cuts)
                     if k <= p and i + 1 >= n - limits[j + 2] + 1)
        letters.append((i, color))
        perm[i], perm[i + 1] = perm[i + 1], perm[i]
    return letters, target


def check_flags(n, cuts):
    letters, target = word(n, cuts)
    base = len(letters) + 1  # carry-free encoding of the graded polynomial
    total = 0
    ends = [0] + cuts + [n]
    for j, p in enumerate(cuts):
        states = {(1 << p) - 1: Counter({0: 1})}
        for i, color in letters:
            src, dst = 1 << i, 2 << i
            cost = base ** color
            # Row action on the exterior power of an elementary matrix.
            for key, poly in list(states.items()):
                if key & src and not key & dst:
                    other = states.setdefault(key ^ src ^ dst, Counter())
                    for expon, count in poly.items():
                        other[expon + cost] += count
        cols = sum(1 << target.index(a) for a in range(1, p + 1))
        cols2 = cols ^ (1 << target.index(p)) ^ (1 << target.index(p + 1))
        den, num = states[cols], states[cols2]
        assert len(den) == 1 and sum(den.values()) == 1
        assert len(num) == 1
        r = ends[j + 2] - ends[j]
        a, b = next(iter(den)), next(iter(num))
        for idx in range(len(cuts)):
            assert (a // (base ** idx)) % base - (b // (base ** idx)) % base == (
                r - 1 if idx == j else 0)
        total += sum(num.values())
    return total


def check_period(kmax):
    """Gr(2,4) is Q^4 in P^5. Three Plucker sections give a plane conic."""
    ambient = [Fraction(factorial(2*k), factorial(k)**6)
               for k in range(kmax + 1)]
    shifted = [ambient[k] * factorial(k)**3 for k in range(kmax + 1)]
    c = shifted[1]
    assert c == 2
    for k in range(kmax + 1):
        coef = sum(shifted[k-j] * Fraction((-c)**j, factorial(j))
                   for j in range(k + 1))
        expected = 0 if k % 2 else Fraction(1, factorial(k//2)**2)
        assert coef == expected
    # In the three-column model 4 sqrt(2) (h1 h2 h3)^(1/4) - sum h_j
    # has its maximum at (4,4,4), and c subtracts two.
    u = 4
    assert (4*u)**4 == 4**4 * 4 * u**3
    assert 4*u - 3*u - c == 2


if __name__ == "__main__":
    flags = cuts_tested = monomials = 0
    for n in range(2, 11):
        for mask in range(1, 1 << (n - 1)):
            cuts = [i for i in range(1, n) if mask & (1 << (i - 1))]
            monomials += check_flags(n, cuts)
            cuts_tested += len(cuts)
            flags += 1
    assert flags == 1013
    print(f"Type A, n = 2 to 10: {flags} flags, {cuts_tested} cuts, "
          f"{monomials} numerator paths. All degree vectors agree.")
    check_period(100)
    print("Gr(2,4), three hyperplanes: exact degree 0 to 100, c = 2, G* = 4, T = 2.")

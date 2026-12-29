"""Integer root squaring and a strict Rouché test, independent of phase bounds."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import prod

from flint import fmpq, fmpz, fmpz_poly

from check import compute


def trial_radius(K, d, r, c):
    # This is only a search heuristic. No accuracy assumptions enter the test.
    x = [1.]*len(K)
    for _ in range(400):
        L = [sum(a*b for a, b in zip(x, row)) for row in d]
        x = [prod(a**b for a, b in zip(L, col))**(1./k)
             for col, k in zip(zip(*d), K)]
    v = sum(a*b for a, b in zip(x, r))-c
    return int(v*(1 << 30))-1, 1 << 30


def separate(P, c, b, den):
    """Exactly one simple root outside a dyadic radius, real positive, > c."""
    N = P.degree()
    assert N > 0 and P[N] == 1 and c > 0
    assert b > den*c and P(fmpq(b, den)) < 0
    F = fmpz_poly([P[i]*b**i*den**(N-i) for i in range(N+1)])
    E = fmpz(0)
    t = fmpz_poly([0, 1])
    for k in range(35):
        norm = sum(abs(a) for a in F.coeffs())
        if 2*abs(F[N-1]) > norm+E:
            return k
        # Root squaring, with L^1 error relative to a positive scalar multiple.
        a = F.coeffs()
        G = fmpz_poly(a[::2])**2 - t*fmpz_poly(a[1::2])**2
        E = E*(2*norm+E)
        shift = max(0, max(abs(v).bit_length() for v in G.coeffs())-2048)
        if shift:
            G = fmpz_poly([v >> shift for v in G.coeffs()])
            E = (E >> shift)+N+2
        F = G
        assert E < sum(abs(v) for v in F.coeffs())
    raise ValueError("No separating radius in search")


def inputs():
    # Two factors with one or two equations, up to permutation of the equations.
    for l in [1, 2]:
        for d in combinations_with_replacement(product(range(1, 4), repeat=2), l):
            for r in [(1, 1), (1, 2), (1, 3), (1, 5), (1, 8)]:
                yield r, d
    for r in [(1, 1, 1), (1, 1, 3), (1, 2, 3)]:
        for d in product(range(1, 3), repeat=3):
            yield r, (d,)
    for l in range(3, 7):
        for t in range(1, 5):
            yield (1, t), ((1, 1),)*(l-1)+((1, 2),)
            yield (1, t), ((1, 1),)*(l-1)+((2, 1),)
    for t in range(3, 65):
        yield (1, t), ((1, 1),)


def main():
    seen = set()
    counts = Counter()
    powers = Counter()
    for r, d in inputs():
        K = tuple(t+sum(col) for t, col in zip(r, zip(*d)))
        if (K, d) in seen or sum(K)-len(K)-len(d) < 3:
            continue
        seen.add((K, d))
        P, _, _, c, full = compute(K, d)
        k = separate(P, c, *trial_radius(K, d, r, c))
        counts[r.count(1)] += 1
        powers[k] += 1
        assert P.degree() <= min(full, prod(K))
        if d == ((1, 1),) and r[1] in (3, 8, 16, 32, 64):
            print("P^1 x P^%d, (1,1), degree %d, squarings %d" % (r[1], P.degree(), k))
    print("number of contributing columns and counts", sorted(counts.items()))
    print("squarings and counts", sorted(powers.items()))
    print("strictly separated", len(seen))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()

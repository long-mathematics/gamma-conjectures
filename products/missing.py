"""Check the raw divisor equations in examples with zero entries, before correction."""
from collections import Counter
from itertools import product
from math import prod

from check import operators
from origin import separate, trial_radius


def samples():
    for a, b, c, d in product(range(1, 3), repeat=4):
        for r in ((1, 1, 1), (1, 2, 1), (1, 1, 2), (1, 2, 3), (2, 1, 2)):
            yield ((a, b, 0), (0, c, d)), r
    for a, b in product(range(1, 3), repeat=2):
        for r in ((1, 1, 1), (1, 1, 2), (2, 1, 3)):
            yield ((1, 1, 0), (0, 1, a), (1, 0, b)), r
    for r in ((1, 1), (1, 2)):
        for a in range(2, 6):
            yield ((1, 1), (a, 0)), r
            yield ((1, 1), (0, a)), r
            yield ((1, 1), (1, 1), (0, a)), r
    # One, two or three groups of leaves, with repeated supporting rows.
    for k in range(2, 5):
        rows = tuple((1,)+tuple(int(i == j) for i in range(k)) for j in range(k))
        for a in (1, k, k+2):
            yield rows, (a,)+(1,)*k
    for t in range(1, 14):
        yield ((1, 1, 0), (1, 0, 1)), (1, 1, t)
    # A doubled incidence with a large neighbor and a large column with two twos.
    yield ((2, 3), (0, 2)), (1, 1)
    yield ((2, 2, 0), (0, 2, 1)), (1, 1, 1)
    yield ((1, 1, 0), (1, 0, 1), (0, 3, 0)), (1, 1, 1)


def main():
    seen = set()
    ccount = Counter()
    gcount = Counter()
    maximum = (0, 0)
    for rows, r in samples():
        if (rows, r) in seen:
            continue
        seen.add((rows, r))
        K = tuple(a+sum(col) for a, col in zip(r, zip(*rows)))
        I = [i for i, a in enumerate(r) if a == 1]
        large = {i for i in I if sum(max(0, v[i]-1) for v in rows) >= 2}
        for i in I:
            if i not in large:
                shared = [v for v in rows if sum(v[k] > 0 for k in I) > 1]
                h = sum(v[i] for v in shared)
                g = sum(v[i] for v in shared if any(v[k] for k in large))
                gcount[h, g] += 1
        _, M, c = operators(K, rows)
        F = M.charpoly()
        assert F.degree() == prod(K) and F(-c) == 0
        k = separate(F, c, *trial_radius(K, rows, r, c))
        maximum = max(maximum[0], k), max(maximum[1], prod(K))
        ccount[len(I)] += 1
    print('arrays by number of contributing columns', sorted(ccount.items()))
    print('small columns by (h,g)', sorted(gcount.items()))
    print('strictly separated before cancellation', len(seen),
          'maximal squarings', maximum[0], 'maximal degree', maximum[1])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    main()

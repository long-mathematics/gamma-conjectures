"""Exact section factors and all equal-sum groups in small Grassmannians."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb

from flint import fmpz_poly

def check(r):
    M = fmpz_poly.cyclotomic(2*r)
    x = fmpz_poly([0, 1])
    one = fmpz_poly([1])
    zero = fmpz_poly()
    powers = [x**j % M for j in range(2*r)]
    assert powers[r] == -one
    total = tested = groups = largest = 0
    for k in range(1, r):
        W = [j for j in range(-2*r, 2*r+1)
             if abs(Q(1, 673)+Q(k-1+2*j, r)) < 1]
        assert len(W) == r
        partitions, signatures, heights = set(), set(), Counter()
        for J in combinations(W, k):
            total += 1
            shape = tuple(max(W)-j-k+i+1 for i, j in enumerate(J))
            assert r-k >= shape[0] and list(shape) == sorted(shape, reverse=True)
            assert shape[-1] >= 0
            partitions.add(shape)
            # Jacobi-Trudi via the complete symmetric recursion on the chosen roots.
            H = [one]+[zero]*(r-1)
            exponent = 0
            E = [one]+[zero]*k
            for j in J:
                w = k-1+2*j
                exponent += w
                z = powers[w % (2*r)]
                for l in range(1, r):
                    H[l] = (H[l]+z*H[l-1]) % M
                for l in range(k, 0, -1):
                    E[l] = (E[l]+z*E[l-1]) % M
            assert E[k] == powers[exponent % (2*r)] and exponent % 2 == 0
            # Entries above the Jacobi-Trudi diagonal are zero for h<k.
            assert all(not H[l] for l in range(r-k+1, r))
            for h in range(r):
                T = (H[r-k]**h if h < k else E[k]**(r-h)) % M
                assert T == powers[-h*exponent % (2*r)]
                tested += 1
            signature = tuple(tuple(map(int, a.coeffs())) for a in E[1:])
            signatures.add(signature)
            heights[signature[0]] += 1
        assert len(partitions) == len(signatures) == comb(r, k)
        groups += sum(v > 1 for v in heights.values())
        largest = max(largest, max(heights.values()))
    return total, tested, groups, largest

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    tot = [0, 0, 0]
    for r in range(2, 14):
        a, b, c, d = check(r)
        print('rank', r, 'columns', a, 'sections', b, 'collisions', c, 'max block', d)
        tot = [x+y for x, y in zip(tot, (a, b, c))]
    print('totals', *tot)

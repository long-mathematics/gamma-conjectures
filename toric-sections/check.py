"""Independent constant terms and coupled contour tests."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, prod
from flint import acb, arb, ctx


def multiply(f, g):
    h = Counter()
    for u, a in f.items():
        for v, b in g.items():
            h[tuple(i+j for i, j in zip(u, v))] += a*b
    return h


def projective(dims, groups, limit, name):
    # Product of projective spaces. Each group lists the number of
    # selected coordinate rays in each factor, omitting the negative rays.
    residual = [n+1-sum(row) for n, row in zip(dims, zip(*groups))]
    assert min(residual) >= 1
    allocations = []
    for j in range(len(dims)):
        row = [l for l, counts in enumerate(groups) for _ in range(counts[j])]
        allocations.append(row + [-1]*(dims[j]-len(row)))
    rank = sum(dims)-len(groups)
    zero = (0,)*rank
    basis = [tuple(int(i == j) for i in range(rank)) for j in range(rank)]
    cursor, seen = 0, set()
    W = Counter()
    sums = [Counter({zero: 1}) for _ in groups]
    vecs = []
    for row in allocations:
        selected = []
        for l in row:
            if l >= 0 and l not in seen:
                seen.add(l)
                continue
            v = basis[cursor]
            cursor += 1
            if l == -1:
                W[v] += 1
            else:
                sums[l][v] += 1
            selected.append(v)
        vecs.append(tuple(-sum(u[i] for u in selected) for i in range(rank)))
    assert cursor == rank
    for j, v in enumerate(vecs):
        term = Counter({v: 1})
        for l, group in enumerate(groups):
            for _ in range(group[j]):
                term = multiply(term, sums[l])
        W += term
    power = Counter({zero: 1})
    for d in range(limit+1):
        coeff = Fraction(0)
        for k in product(*(range(d//r+1) for r in residual)):
            if sum(i*j for i, j in zip(k, residual)) != d:
                continue
            n = prod(factorial(sum(i*j for i, j in zip(k, g))) for g in groups)
            m = prod(factorial(i)**(j+1) for i, j in zip(k, dims))
            coeff += Fraction(factorial(d)*n, m)
        assert coeff == power[zero]
        if d < limit:
            power = multiply(power, W)
    print(name, "through", limit, "shift", W[zero])


def blowup(limit):
    # Hirzebruch F1 with a section in D4. Relation (a,b,a,a+b)
    # with positive lifts (2,3,5,1) gives W=2R+3+5/R.
    raw = Counter({(0,): 1})
    shifted = raw.copy()
    W = Counter({(1,): 2, (0,): 3, (-1,): 5})
    f = Counter({(1,): 2, (-1,): 5})
    for d in range(limit+1):
        coeff = sum(Fraction(factorial(d)*factorial(d-a)*10**a*3**(d-2*a),
                             factorial(a)**2*factorial(d-2*a)*factorial(d-a))
                    for a in range(d//2+1))
        assert raw[(0,)] == coeff
        expected = 0 if d % 2 else factorial(d)*10**(d//2)//factorial(d//2)**2
        assert shifted[(0,)] == expected
        raw, shifted = multiply(raw, W), multiply(shifted, f)
    print("F1 section through", limit, "shift 3 at (2,3,5,1)")


def edge():
    # Ball tests on both sides of the lifted log-branch cut, on very
    # small displacements, and on rows of mass close to one.
    ctx.prec = 224
    delta = arb(1)/10000
    b = arb(1)/100
    angle = arb.pi()+delta
    I = acb(0, 1)
    paths = [acb(0)]
    for t in [arb(2)**-45, arb(1)/4, arb(3), arb(32)]:
        paths.append(t - I*delta*(1-(-t).exp()))
        paths.append((-b+I)*angle+t)
    for t in [arb(2)**-40, arb(1)/8, arb(2), arb.pi(), angle]:
        paths.append((-b+I)*t)
    count = 0
    for weights, denom in [((1, 1, 2), 7), ((1, 2, 4), 8),
                           ((1, 5, 93), 100), ((33, 33, 33), 100)]:
        a = [arb(i)/denom for i in weights]
        for idx in product(range(len(paths)), repeat=3):
            if not any(idx):
                continue
            logs = [paths[i] for i in idx]
            mean = sum(x*y for x, y in zip(logs, a))
            rem = mean.exp()-1-sum((x.exp()-1)*y for x, y in zip(logs, a))
            assert rem.imag > arb(2)**-26 * abs(rem)
            count += 1
    print(count, "coupled edge tests passed")


if __name__ == "__main__":
    projective([2], [[2]], 32, "conic")
    projective([4], [[2], [2]], 12, "two quadrics")
    projective([1, 2], [[1, 1]], 15, "bidegree (1,1)")
    projective([2, 3], [[1, 2], [1, 1]], 8, "bidegrees (1,2),(1,1)")
    blowup(30)
    edge()

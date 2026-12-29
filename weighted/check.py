"""Exact checks of the numerical identities, independent of the Chow argument."""
from collections import Counter
from fractions import Fraction as Q
from math import factorial, prod


def linear_product(pairs):
    """Coefficients in ascending powers of z of prod(a + bz)."""
    p = [Q(1)]
    for a, b in pairs:
        p = [a*x + b*y for x, y in zip(p + [0], [0] + p)]
    return p


def internal(weights):
    return [(w, a) for w in weights for a in range(1, w)]


def verify(w, d):
    n, r = len(w) - len(d) - 1, sum(w) - sum(d)
    m = n + 1 - r
    assert n >= 2 and r > 0
    residual = Counter(Q(a, v) for v, a in internal(d))
    residual.subtract(Q(a, v) for v, a in internal(w))
    assert all(i >= 0 for i in residual.values())
    B = list(residual.elements())
    assert len(B) == m and Counter(B) == Counter(1-b for b in B)
    V = Q(prod(d), prod(w))
    C = Q(prod(map(factorial, d)), prod(map(factorial, w)))
    D = Q(prod(v**v for v in d), prod(v**v for v in w))
    assert prod(B) == C / D <= Q(1, 2**m)
    kernel = [D*x/V for x in linear_product((b, 1-b) for b in B)]
    assert V * kernel[m] == C
    # Compute the push by raw polynomial division modulo h times the
    # coordinate product, before any cancellation of fractions.
    for x in range(-1, m):
        def product(u):
            return linear_product(((v-a)*x+a, v) for v, a in internal(u))
        p, rel = product(d), [0] + product(w)
        while len(p) >= len(rel):
            scale = p[-1]/rel[-1]
            for i in range(1, len(rel) + 1):
                p[-i] -= scale * rel[-i]
            assert p.pop() == 0
        assert p[-1]/rel[-1] == sum(c*x**i for i, c in enumerate(kernel))
    # Clear the two consecutive full mirror coefficients, retaining the
    # indeterminate H. Verify in Q[H] before taking H^(n+1)=0.
    for k in range(1, 6):
        def step(u):
            return [(v*(k-1)+a, v) for v in u for a in range(1, v+1)]
        lhs = linear_product(step(d) + [(k, 1)]*(n+1))
        rhs = linear_product(step(w) + [(k-1+b, 1) for b in B])
        assert lhs == [D*c for c in rhs]
    return kernel, C


def surface(degree, weights, equations, count):
    """Compare all entries on the Picard lattice using the exceptional curves."""
    kernel, C = verify(weights, equations)
    h = (3,) + (-1,)*(9-degree)
    def dot(a, b):
        return a[0]*b[0] - sum(x*y for x, y in zip(a[1:], b[1:]))
    assert dot(h, h) == degree
    ell = len(h)
    roots = [(1, -1, -1, -1) + (0,)*(ell-4)]
    for i in range(1, ell-1):
        roots.append(tuple(int(j == i)-int(j == i+1) for j in range(ell)))
    pending = [(0, 1) + (0,)*(ell-2)]
    orbit = set()
    while pending:
        a = pending.pop()
        if a in orbit:
            continue
        assert dot(h, a) == 1 and dot(a, a) == -1
        orbit.add(a)
        for root in roots:
            e = dot(a, root)
            pending.append(tuple(x + e*y for x, y in zip(a, root)))
    assert len(orbit) == count
    # At degree one the anticanonical pencil also contributes. Blowing up
    # the ninth base point gives Euler number 3+9 with smooth fibers
    # of Euler number zero and generically only simple nodal fibers.
    pencil = 12 if degree == 1 else 0
    for i in range(ell):
        for j in range(ell):
            diag = (i == j) * (1 if i == 0 else -1)
            curves = sum(a[i]*a[j] for a in orbit) + pencil*h[i]*h[j]
            assert curves == kernel[1]*h[i]*h[j] - C*diag
    print("del Pezzo degree", degree, "orbit", len(orbit), "pencil", pencil, "primitive", -C)


if __name__ == "__main__":
    surface(4, [1]*5, [2, 2], 16)
    surface(3, [1]*4, [3], 27)
    surface(2, [1]*3+[2], [4], 56)
    surface(1, [1]*2+[2, 3], [6], 240)
    cases = [
        ([1]*4, []), ([1]*5, [2]), ([1]*6, [5]),
        ([1]*7, [2, 2, 2]), ([1]*9, [2, 3, 3]),
        ([1]*5+[2], [6]), ([1]*5+[2], [4]),
        ([1]*3+[2, 3], [6]), ([1]*5+[4], [8]),
        ([1]*6+[2, 3], [4, 6]), ([1]*6+[2, 2], [4, 4]),
        ([1]*5+[2], [2, 4]), ([1]*4+[2, 3], [1, 3, 2]),
    ]
    for weights, equations in cases:
        verify(weights, equations)
    print(len(cases)+4, "polarizations passed polynomial push and mirror identities")

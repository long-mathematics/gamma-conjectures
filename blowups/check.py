"""Projected order, center logarithms and signs for linear subspace blowups."""
from fractions import Fraction as F

from flint import acb, arb, ctx, fmpq, fmpz_poly

def phase(a):
    return acb(fmpq(a.numerator, a.denominator)).exp_pi_i()

theta = F(1, 673)  # angles divided by pi
step = 20

def check(n, r):
    m, l = r-1, n-r+1
    x = fmpz_poly([0, 1])
    P = 2**(step*(n+1))*x**r*(x+x**r)**l-1
    roots = P.complex_roots()
    assert len(roots) == P.degree() == n+1+m*l and all(w == 1 for z, w in roots)
    values = [(n+1)*z+(l+1)*z**r for z, _ in roots]
    eps = arb(2)**(-step)
    hz = (eps**(n+1)).root(l)
    angle = lambda k: F(2*k+1, m)
    J = [k for k in range(-m, m+1) if abs(theta-angle(k)) < F(1, 2)]
    K = [k for k in range(0, 2*m+1) if abs(theta+1-angle(k)) < F(1, 2)]
    assert J+K == list(range(min(J+K), min(J+K)+m))
    assert min(J+K) <= 0 and all(k >= 0 for k in K)
    groups = [(acb(0), eps, [(n+1)*phase(F(2*i, n+1)) for i in range(n+1)])]
    for k in J+K:
        j, a = k % m, angle(k)
        alpha = m*phase(-a)
        assert (alpha*phase(theta)).real*(1 if k in J else -1) > 0
        # The exponent in (18), divided by pi i, including the factor -i.
        d = -F(1, 2)+F(2*j*r+1, 2*m)-F(r, 2)*a
        assert d.denominator == 1
        assert (d - 1 - r*((k-j)//m)) % 2 == 0
        center = [l*phase((r*a+2*i)/l) for i in range(l)]
        groups.append((alpha, hz, center))

    def height(z):
        return (phase(theta)*z).real

    labels = []
    for alpha, h, slopes in groups:
        for slope in slopes:
            i, = [i for i, z in enumerate(values) if abs((z-alpha)/h-slope) < FMPQ_TOL]
            labels.append((i, height(alpha), height(slope)))
    assert sorted(i for i, a, u in labels) == list(range(P.degree()))
    for pos, (i, a, u) in enumerate(labels):
        for j, b, v in labels[:pos]:
            if a.overlaps(b):
                assert u > v or u < v
                direction = 1 if u > v else -1
            else:
                direction = 1 if a > b else -1
            assert direction*(height(values[i])-height(values[j])) > 0
    return len(values), len(J), len(K)

FMPQ_TOL = fmpq(1, 256)

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ctx.prec = 480
    total = [0, 0, 0]
    for n in range(2, 13):
        rows = [check(n, r) for r in range(2, n+1)]
        counts = list(map(sum, zip(*rows)))
        total = [a+b for a, b in zip(total, counts)]
        print(n, 'centers', n-1, 'values', counts[0], 'prefix groups', counts[1],
              'suffix groups', counts[2])
    print('total', *total)

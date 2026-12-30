"""Curve means and covariances on P_{P^2}(O+O(2)), with a positive tail bound."""
from flint import arb, ctx, fmpq, fmpz_poly


def moments(t, r):
    c = r**5 * (2+r)
    a, b = arb(c**2 * t**5), arb(c * t**2)
    cutoff = 10*t + 72
    tail = (5*(4*a).root(5) + 2*(4*b).sqrt()).exp() * 27 / (1 << cutoff)
    uncertainty = arb(0, tail.upper())
    sums = [arb(0) for _ in range(6)]
    left = arb(1)
    for k in range(cutoff):
        zeroth, first, second = arb(0), arb(0), arb(0)
        weight = left
        for j in range(cutoff):
            e = 2*k+j
            zeroth += weight
            first += weight*e
            second += weight*e**2
            weight *= b/((j+1)*(e+1))
        left *= a/((k+1)**3 * (2*k+1) * (2*k+2))
        row = [zeroth, k*zeroth, first, k*k*zeroth, k*first, second]
        sums = [x+y for x, y in zip(sums, row)]
    assert tail < sums[0]/10**12
    mass, u, v, a, b, c = [x+uncertainty for x in sums]
    u /= mass
    v /= mass
    return [u, v], [a/mass-u*u, b/mass-u*v, c/mass-v*v]


def predicted(t, r):
    x, y = r**2, r**2 * (2+r)
    f = r*(2+r)/(2*(5+3*r))
    log_g2 = -f * (6/r+3/(5+3*r))
    df = ((2+2*r)*(5+3*r)-3*r*(2+r))/(2*(5+3*r)**2)
    log_g22 = df*log_g2+f*f*(6/r**2+9/(5+3*r)**2)
    mean = [t*x-fmpq(3, 2)-log_g2, t*y+log_g2/2]
    covariance = [t*(x-4*r*f)+2*log_g22, t*2*r*f-log_g22,
                  t*(4*r+3*r**2)*f+log_g22/2]
    return mean, covariance


def test():
    ctx.prec = 160
    x = fmpz_poly([0, 1])
    for r in (fmpq(1, 2), fmpq(3, 4)):
        c = r**5 * (2+r)
        T = r**2 * (5+2*r)
        Q = c.denominator*x**5*(2+x) - c.numerator
        roots = Q.complex_roots()
        assert len(roots) == 6
        values = [z*z*(5+2*z) for z, _ in roots]
        assert sum(v.imag == 0 and v.real > T for v in values) == 1
        assert sum(v.contains(arb(T)) for v in values) == 1
        prev = None
        for t in (8, 16, 32, 64):
            estimates = []
            for exact, asymptotic in zip(moments(t, r), predicted(t, r)):
                errors = [abs(u-v) for u, v in zip(exact, asymptotic)]
                n = max(int((10**7*z).upper().ceil().unique_fmpz()) for z in errors)
                assert all(10**7*z < n for z in errors) and any(10**7*z > n-1 for z in errors)
                estimates.append(n)
            if prev:
                assert all(3*a < 2*b for a, b in zip(estimates, prev))
            print('q2', c, 'T', T, 'time', t, 'error ceilings x 10^7', *estimates)
            prev = estimates


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    test()

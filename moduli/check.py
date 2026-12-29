"""Isolate the complete spectral lists at rational test points.

Use exact univariate elimination and Arb root isolation. No continuation or
wall prediction is used in constructing the lists.
"""
from collections import Counter
from itertools import product
from math import gcd
from flint import acb, arb, fmpq, fmpq_poly, ctx

ctx.prec = 320


def spectrum(a, b, p, h, c):
    B, N = p + b, h + a*b
    g = gcd(h, B)
    j, k = h//g, B//g
    r = pow(j, -1, k) if k > 1 else 0
    t = (1-r*j)//k
    assert r*j + t*k == 1
    # v = y/(ax).  x^h = A and x^B = c/D.
    V = fmpq_poly([0, 1])
    A = (-a)**(a*b)*(1-V)**(a*b)
    D = (-1)**b*a**B*V**p*(1-V)**b
    R = A**k * D**j - c**j
    assert R.degree()*g == B*N
    result = []
    for v, multiplicity in R.complex_roots():
        assert multiplicity == 1
        Q = (-a)**(a*b)*(1-v)**(a*b)
        S = c/((-1)**b*a**B*v**p*(1-v)**b)
        X = Q**r*S**t
        if v.imag.is_zero():
            assert 0 in X.imag
            X = acb(X.real)
        x0 = X.root(g)
        for index in range(g):
            x = x0 * acb(0, arb.pi()*2*index/g).exp()
            y = a*x*v
            z = y-a*x
            assert (x**N-z**(a*b)).contains(0)
            assert (y**p*z**b-c).contains(0)
            u = h*x+B*y
            assert u.is_finite() and u.rad() < arb('1e-35')*(1+abs(u))
            result.append((x, y, z, u))
    assert len(result) == N*B
    return result


def classify(values):
    positive = [w for w in values if all(
        0 in z.imag and z.real > 0 for z in w[:3])]
    assert len(positive) == 1
    _, yp, _, T = positive[0]
    for w in values:
        if w is positive[0]:
            continue
        assert w[1].real < yp.real
        assert not (abs(w[1]) > abs(yp))
    peaks = [w for w in values if not any(
        v[3].real > w[3].real for v in values)]
    if len(peaks) == 1:
        x, y, z, u = peaks[0]
        assert 0 in u.imag and x.real > 0
        if z.real > 0:
            assert peaks[0] is positive[0]
            return 'Gamma'
        assert z.real < 0 and u.real > T.real
        return 'subbundle'
    assert all(0 not in w[3].imag and w[3].real > T.real for w in peaks)
    assert all(any(w[3].conjugate().overlaps(v[3]) for v in peaks)
               for w in peaks)
    return 'no SR'


def moduli(a, b, p, h, values):
    B, g = p+b, gcd(h, p+b)
    m = p*h//g
    even = (b*h+a*b*B)//g % 2 == 0
    expected = g if even or m == 1 else 2*g
    prop = b % 2 == 0 or (a % 2 == 0 and m == 1)
    largest = max(abs(w[3]).lower() for w in values)
    peaks = [w for w in values if not (abs(w[3]) < largest)]
    assert all(not u[3].overlaps(v[3]) for i, u in enumerate(peaks)
               for v in peaks[:i])
    pos = [w for w in peaks if all(
        0 in z.imag and z.real > 0 for z in w[:3])]
    if pos:
        assert len(peaks) == g
        return 'positive'
    assert len(peaks) == expected
    real = [w for w in peaks if 0 in w[3].imag and w[3].real > 0]
    assert len(real) == int(prop)
    return 'second orbit' if real else 'no O'


def grid():
    cases = Counter()
    radii = Counter()
    count = 0
    for a, b, p, h in product(range(1, 5), repeat=4):
        params = (a, b, p, h)
        low = 'no SR'
        if a*b % 2 and h <= 2:
            low = 'Gamma'
        if b % 2 == 0 or (p == 1 and a % 2 == 0):
            low = 'subbundle'
        last = low
        passed_wall = False
        for i, c in enumerate((fmpq(1, 2**(24*p)), fmpq(7, 13),
                               fmpq((4*a**(a*b+1))**(p+b)))):
            values = spectrum(*params, c)
            result = classify(values)
            side = moduli(*params, values)
            radii[i, side] += 1
            if side == 'positive':
                assert i > 0 and result == 'Gamma'
                passed_wall = True
            else:
                assert i < 2 and not passed_wall
                if side == 'second orbit':
                    assert result == 'subbundle'
            if i == 0:
                assert result == low, (params, result)
            if i == 2:
                assert result == 'Gamma'
            assert result == 'Gamma' or result == last
            last = result
            cases[i, result] += 1
            count += len(values)
    print("two-summand bundles:", 4**4, "spectra:", sum(cases.values()),
          "points:", count)
    for (i, result), size in sorted(cases.items()):
        print(('small', '7/13', 'large')[i], result, size)
    for (i, result), size in sorted(radii.items()):
        print('modulus', ('small', '7/13', 'large')[i], result, size)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    grid()

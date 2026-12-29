"""Exact small cases for the row estimates in the nef modulus proof."""
from fractions import Fraction as Q
from math import comb, isqrt, factorial

from sympy import Poly, Rational, symbols


def positive_polynomial():
    # t=sqrt(S), u=t-c. The only case that uses a polynomial certificate.
    t, u = symbols('t u')
    a = Rational(1, 4)
    p = 1+2*u+2*u**2+Rational(4, 3)*u**3
    A = (t**2*(1-a)+a*(1+a))*p-2*a*t**2
    B = (1-a)**2*p**2*((t**2+a)**2-4*a*t**2*(t-u)**2)
    F = Poly(144*(A*A-B), t, u)
    # Substitute t=1/(1+x), u=t*y/(1+y); clear denominators.
    n, m = F.total_degree(), F.degree(u)
    data = [[0]*(m+1) for _ in range(n+1)]
    for (i, j), b in F.terms():
        for k in range(n-i-j+1):
            for l in range(j, m+1):
                data[k][l] += b*comb(n-i-j, k)*comb(m-j, l-j)
    assert min(map(min, data)) >= 0
    assert data[0][2] > 0 and data[2][0] > 0
    print('squared inequality, cleared degrees', n, m, 'nonnegative coefficients')
    print('row sums', [int(sum(row)) for row in data])


def root(p, d):
    # Positive solution of x^2 = d(x+p), rounded down.
    return (d+Q(isqrt((d*d+4*d*p)*10**6), 1000))/2


def columns():
    minima = {}
    tests = 0
    for C in [1, 2]:
        for h in range(2, 100):
            for g in range(h+1):
                H = h+2*g+(g == 1)
                if H >= 100:
                    continue
                P = C*(H+1)
                x, y = root(P, 1), root(P, 16)
                for ordinary, heavy in [(0, 0), (1, 0), (0, 1)]:
                    if ordinary+heavy > C-1 or 2*ordinary > h-g or 2*heavy > g:
                        continue
                    L = C*(1+x/P)**(h-g-2*ordinary)*(1+y/P)**(g-2*heavy)
                    L *= (1+x/(2*P))**(2*ordinary)*(1+y/(2*P))**(2*heavy)
                    assert L > H+1
                    key = (C, ordinary, heavy)
                    val = L/(H+1)
                    if key not in minima or val < minima[key][0]:
                        minima[key] = val, h, g
                    tests += 1
    print('column tests for H below 100', tests)
    for key, (value, h, g) in minima.items():
        print('C and double flags', key, 'minimum at', h, g, 'ratio above',
              Q((10**5*value).__floor__()-1, 10**5))
    assert sum(Q(24, 5)**k/factorial(k) for k in range(15)) > 101
    assert sum(Q(2)**k/factorial(k) for k in range(7)) > 7
    assert sum(Q(1, factorial(k)) for k in range(5)) > Q(8, 3)
    p = Q(64, 25)
    assert (1+Q(217, 100)/p)*(1+1/p) > p
    assert Q(217, 100)**2 < Q(217, 100)+p
    assert p > Q(7, 6)*Q(13, 6)
    print('exponential and one-row rational thresholds checked')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    positive_polynomial()
    columns()

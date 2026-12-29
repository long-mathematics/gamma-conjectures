"""Check two exact walls and coefficient ratios by direct factorial sums."""
from flint import fmpz, fmpq, arb, ctx
from sympy import Rational, simplify, sqrt

ctx.prec = 208


def primitive_ratio(n, c, k):
    harmonic, factorial = [fmpq(0)], [fmpz(1)]
    for j in range(1, n*k+2):
        harmonic.append(harmonic[-1] + fmpq(1, j))
        factorial.append(factorial[-1]*j)
    scalar = derivative = fmpq(0)
    for e in range(k//2+1):
        d = k-2*e
        j = e-n*d
        coeff = c**e/(factorial[d]**(n+1)*factorial[e])
        if j >= 0:
            w = coeff/factorial[j]
            scalar += w
            derivative += w*(-2*(n+1)*harmonic[d] + harmonic[e]
                             + (2*n+1)*harmonic[j])
        else:
            derivative += (-1)**(-j)*(2*n+1)*coeff*factorial[-j-1]
    assert scalar > 0
    return arb(derivative/scalar) - arb(c).log()


def check(n, num, den):
    r = (2*n+1)*(sqrt(2*n+1)-1)/8
    s = (2*n+1)*(sqrt(2*n+1)+1)/8
    c = Rational(num, den)
    for v in (r, -s):
        assert simplify(v**(2*n+1)*(v+n)-c) == 0
    assert simplify(r**n*(2*r+2*n+1)-s**n*(-2*s+2*n+1)) == 0
    K = 2*n+1
    assert c/n**(2+2*n) < Rational(K**K, (K+1)**(K+1))

    a = arb(2*n+1)*(arb(2*n+1).sqrt()-1)/8
    b = arb(2*n+1)*(arb(2*n+1).sqrt()+1)/8

    def det(t):
        return t**(n*(n+1))*(2*(n+1)*t+n*(2*n+1))

    amp = 2*arb.pi()*(2*n+1)*(-det(a)/det(-b)).sqrt()
    print('n', n, 'wall', c, 'amplitude', amp.str(13, radius=False))
    for k in (300, 301, 600, 601, 1200, 1201):
        ratio = primitive_ratio(n, fmpq(num, den), k)
        assert ratio.rad() < arb('1e-40')
        assert 3 < k*((-1)**(n*k)*ratio-amp) < 4
        print(k, ratio.str(13, radius=False))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    check(1, 27, 1024)
    check(2, 3125, 4096)

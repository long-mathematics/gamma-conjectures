"""Finite checks for the bundle argument. Run with ordinary Python 3."""

from fractions import Fraction as F
from decimal import Decimal, localcontext
from math import exp, factorial as fac, lgamma, log, prod


def mul(pair, value, slope):
    c, d = pair
    return c * value, d * value + c * slope


def div(pair, value, slope):
    c, d = pair
    return c / value, (d * value - c * slope) / (value * value)


def gkz(n, size):
    """Use both toric shift equations over Q[e]/e^2.

    Substitute H=2e and xi=-e. The shift in a is always invertible
    on its left side. The shift in b can be singular and is checked
    as an equality without inverting it at b=na.
    """
    p = 2 * n + 1
    terms = {}
    table = []
    for D in range(size + 1):
        scalar = primitive = F(0)
        for b in range(D // 2 + 1):
            a = D - 2 * b
            c = b - n * a
            if a:
                x = terms[a - 1, b]
                for j in range(1, n + 1):
                    x = mul(x, c + j, -p)
                for j in range(n + 1):
                    x = div(x, a, 2)
            elif b:
                x = div(div(terms[0, b - 1], b, -1), b, -p)
            else:
                x = F(1), F(0)
            if b:
                assert mul(mul(x, b, -1), c, -p) == terms[a, b - 1]
            else:
                assert mul(mul(x, 0, -1), c, -p) == (0, 0)
            terms[a, b] = x
            scalar += x[0]
            primitive += x[1]
        table.append((scalar * fac(D), primitive * fac(D)))
    return table


def closed(n, D, harmonic):
    p = 2 * n + 1
    scalar = primitive = F(0)
    for a in range(D % 2, D // p + 1, 2):
        b = (D - a) // 2
        c = b - n * a
        coeff = F(fac(D), fac(a) ** (n + 1) * fac(b) * fac(c))
        scalar += coeff
        primitive += coeff * (-2 * (n + 1) * harmonic[a]
                              + harmonic[b] + p * harmonic[c])
    if D:
        B = F(fac(n * D - 1), fac(D) ** n)
        R = sum(F((-1) ** b * (fac(D) // fac(D - 2 * b)) ** (n + 1)
                  * fac(n * D - p * b - 1), fac(b) * fac(n * D - 1))
                for b in range((n * D - 1) // p + 1))
        primitive += p * (-1) ** (n * D) * B * R
    return scalar, primitive


def real_root(n, positive):
    l, u = (0., 1.) if positive else (-n - 1., -float(n))
    for _ in range(70):
        mid = (l + u) / 2
        if (mid ** (2 * n + 1) * (mid + n) < 1) == positive:
            l = mid
        else:
            u = mid
    return (l + u) / 2


def log_ratio(n, D):
    """Numerical evaluation using scaled terms, not an interval bound."""
    p = 2 * n + 1
    with localcontext() as ctx:
        ctx.prec = 80
        term = R = Decimal(1)
        for b in range((n * D - 1) // p):
            a = D - 2 * b
            u = n * D - p * b
            term *= -Decimal((a * (a - 1)) ** (n + 1))
            term /= (b + 1) * prod(range(u - p, u))
            R += term
    # Logarithm of the absolute c<0 contribution.
    negative = log(p) + lgamma(n * D) - n * lgamma(D + 1) + float(R.ln())
    # Sum the nonnegative scalar terms on a logarithmic scale.
    logs = []
    for a in range(D % 2, D // p + 1, 2):
        b = (D - a) // 2
        c = b - n * a
        logs.append(lgamma(D + 1) - (n + 1) * lgamma(a + 1)
                    - lgamma(b + 1) - lgamma(c + 1))
    m = max(logs)
    scalar = m + log(sum(exp(x - m) for x in logs))
    # The c>=0 primitive terms are negligible relative to c<0 here.
    assert negative - scalar > 200 + log((2 * p + 3) * (1 + log(D)))
    return negative - scalar


def main():
    if not __debug__:
        raise SystemExit("Run without -O to keep assertions enabled.")
    size = 100
    h = [F(0)]
    for j in range(1, size + 1):
        h.append(h[-1] + F(1, j))
    for n in range(1, 9):
        data = gkz(n, size)
        for D, row in enumerate(data):
            scalar, primitive = row
            assert row == closed(n, D, h)
            assert scalar.denominator == 1
            assert 0 <= scalar <= (n + 3) ** D
            assert (scalar > 0) == (D % 2 == 0 or D >= 2 * n + 1)
            if n >= 3 and D >= 2 * n + 1:
                assert primitive * (-1) ** (n * D) > 0
        print(f"n={n}, degrees 0..{size}, exact shifts and sums agree")
        if n < 3:
            continue
        # The following is a numerical diagnostic, separate from the assertions.
        a, b = [real_root(n, sign) for sign in (False, True)]
        spectral = n * log(abs(a / b)) + log((2 * a + 2 * n + 1) / (2 * b + 2 * n + 1))
        g, p = data[size]
        h0, q = data[size - 1]
        measured = log(abs(float(p * h0 / (q * g))))
        large = log_ratio(n, 20000) - log_ratio(n, 19999)
        print(f"  log step at {size} = {measured:.8f}, at 20000 = {large:.8f}, "
              f"limit = {spectral:.8f}")


if __name__ == "__main__":
    main()

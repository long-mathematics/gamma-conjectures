"""Directly test the degree-four row and Gaussian constants in the middle chamber."""
from flint import acb, arb, ctx, fmpq

ctx.prec = 224


def saddle(lo, hi):
    def f(v):
        return v**42*(v-1)**34*(v-3)**74-1

    assert f(lo) < 0 < f(hi)
    for _ in range(185):
        mid = (lo+hi)/2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    v = arb(lo).union(arb(hi))
    s = ((v-1)**2*(v-3)**6).root(7)
    r = s*v
    height = 7*s+10*r
    K = 1500/s+294/r+578/(r-s)+2738/(r-3*s)
    assert K > 0
    C = (height**12/((2*arb.pi())**11*(2*arb.pi()*K).sqrt())
         / (s**7*s.sqrt()*r**3*(r-s)*abs(r-3*s)))
    return height, C


def evaluate(k):
    # Remove the exterior Gamma class. Compute the rank and H^2
    # coefficient after xi = -7H/10. No saddle data enter this sum.
    scalar = row = arb(0)
    for d in range(3*k % 10, k//17+1, 10):
        assert (k-7*d) % 10 == 0
        e = (k-7*d)//10
        if e < d:
            continue
        # x = d or e-a*d, z is the corresponding divisor in units of H.
        factors = [(d, 15, 10), (e, 6, -7), (e-d, 2, -17)]
        v = e-3*d
        if v < 0:
            log = 2*arb(-v).lgamma()-sum(m*arb(x+1).lgamma() for x, m, z in factors)
            row += log.exp()*1369/100
        else:
            factors.append((v, 2, -37))
            term = (-sum(m*arb(x+1).lgamma() for x, m, z in factors)).exp()
            der = -sum(m*z*arb(x+1).digamma() for x, m, z in factors)
            der2 = -sum(m*z*z*acb(x+1).polygamma(1).real for x, m, z in factors)
            scalar += term
            row += term*(der*der+der2)/200
    return scalar, row


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    M, C = saddle(fmpq(6, 5), fmpq(13, 10))
    T, D = saddle(fmpq(33, 10), fmpq(34, 10))
    assert arb('20.50590') < M < arb('20.50591')
    assert arb('20.49735') < T < arb('20.49736')
    print('M/T', (M/T).str(13, radius=False))
    for k in (48000, 96000, 192000, 384000, 768000):
        G, L = evaluate(k)
        scale = arb(k+1).gamma()*arb(k)**11*arb(k).sqrt()
        rank = G*scale/T**k/D
        row = L*scale/M**k/C*100/1369/(2*arb.pi())**2
        print(k, 'rank', rank.str(11, radius=False), 'row', row.str(11, radius=False),
              'ratio', (L/G).str(11, radius=False))
        assert G > 0 and rank.rad() < arb('1e-40') and row.rad() < arb('1e-40')
        assert 19 < k*(1-row) < 20
        if k >= 384000:
            assert 60 < k*(1-rank) < 61

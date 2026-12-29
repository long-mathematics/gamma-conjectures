"""Compare the sharp bound and the two positive thresholds to algebraic spectra."""
from collections import Counter
from math import gcd, prod

from flint import acb, arb, fmpq, fmpq_poly, ctx

ctx.prec = 212


def trial(a, b, h, c, display=False):
    N = h+sum(x*y for x, y in zip(a, b))
    B = sum(b)
    g = gcd(h, B)
    H, K = h//g, B//g
    t = pow(H, -1, K) if K > 1 else 0
    r = (1-H*t)//K
    assert H*t+K*r == 1
    p = [x*y for x, y in zip(a, b)]
    power = [y*(H+K*x) for x, y in zip(a, b)]
    V = fmpq_poly([0, 1])
    F = prod((V-x)**z for x, z in zip(a, power))
    assert g*F.degree() == N*B
    A = [sum(p[i+1:]) for i in range(len(a))]
    D = [sum(b[i+1:]) for i in range(len(a))]
    # Both signs of the eliminant include every critical point of the
    # positive weight. Use a square factorization for the largest case.
    roots = {}
    for sign in (1, -1):
        if display and sign == -1:
            assert all(z % 2 == 0 for z in power)
            continue
        if display:
            P = prod((V-x)**(z//2) for x, z in zip(a, power))
            assert P*P == F
            sqrt = c.sqrt()
            assert sqrt*sqrt == c
            polys = [P+sqrt**H, P-sqrt**H]
        else:
            polys = [F-sign*c**H]
        roots[sign] = [v for poly in polys for v, mult in poly.complex_roots()
                       for _ in range(mult)]
        assert g*len(roots[sign]) == N*B
    rising = {}
    for sign, row in roots.items():
        for v in row:
            if not v.imag.is_zero() or v.real < 0:
                continue
            w = v.real
            assert w > 0
            j = sum(bool(w > x) for x in a)-1
            derivative = sum(z/(w-x) for x, z in zip(a, power))
            assert derivative != 0
            if derivative < 0:
                continue
            assert derivative > 0 and j not in rising
            assert sign == (-1)**(H*D[j]+K*A[j])
            s = prod(abs(w-x)**z for x, z in zip(a, p)).root(h)
            U = s*(h+B*w)
            rising[j] = (U, w, sign)
    T = rising[len(a)-1][0]
    winner = max(rising, key=lambda j: rising[j][0])
    M, slope, expected = rising[winner]
    assert all(rising[j][0] < M for j in rising if j != winner)
    matches = sum(len(row) for row in roots.values())
    near = Counter()
    count = 0
    outside = [False, False]
    for sign, row in roots.items():
        # Work at signed parameters inducing the specified eliminant sign.
        q1, q2 = sign**r, c*sign**t
        for v in row:
            vx = q1*prod((v-x)**z for x, z in zip(a, p))
            vy = q2/prod((v-x)**z for x, z in zip(a, b))
            base = vx**t*vy**r
            if v.imag.is_zero():
                assert 0 in base.imag
                base = acb(base.real)
            primary = base.root(g)
            for j in range(g):
                x = primary*acb(0, 2*arb.pi()*j/g).exp()
                y = v*x
                u = h*x+B*y
                assert (x**N-q1*prod((y-d*x)**z for d, z in zip(a, p))).contains(0)
                assert (prod((y-d*x)**z for d, z in zip(a, b))-q2).contains(0)
                assert u.rad() < arb('1e-22')
                count += 1
                if not abs(u) < M:
                    assert sign == expected and v.imag.is_zero()
                    assert v.real.overlaps(slope) and abs(u).overlaps(M)
                    near[sign] += 1
                if sign == 1:
                    for pos, value in enumerate((u.real, abs(u))):
                        if not value < T and not value > T:
                            assert v.imag.is_zero() and v.real.overlaps(rising[len(a)-1][1])
                        if value > T:
                            outside[pos] = True
    assert near[expected] == g and count == g*matches
    assert not outside[0] or outside[1]
    if expected == 1:
        assert outside[1] == (winner != len(a)-1)
    if A[winner] % 2 == D[winner] % 2 == 0:
        assert outside[0] == (winner != len(a)-1)
    if display:
        print('c', c, 'winner', winner, 'M', M.str(10, radius=False),
              'T', T.str(10, radius=False), 'roots', count)
    return winner, tuple(map(int, outside)), count, expected


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    total = 0
    for i, c in enumerate((fmpq(1, 4), fmpq(1), fmpq(4))):
        w, bits, n, sign = trial((0, 1, 3), (6, 2, 2), 7, c, True)
        assert w == i and sign == 1
        total += n
    cnt = Counter()
    for a in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (0, 1, 2, 4)):
        for b in ((1, 1, 1, 1), (2, 2, 1, 1), (1, 1, 2, 2), (2, 2, 2, 2)):
            for h in (1, 2, 3):
                prev = (1, 1)
                for c in (fmpq(1, 2**30), fmpq(2, 3), fmpq(19, 4), fmpq(2**58)):
                    w, bits, n, sign = trial(a, b[:len(a)], h, c)
                    assert all(u >= v for u, v in zip(prev, bits))
                    cnt[bits, sign] += 1
                    total += n
                    prev = bits
    for key in sorted(cnt):
        print('above T (real, modulus), winner sign', key, cnt[key])
    print('points', total)

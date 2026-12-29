"""Finite checks of the boundary constants, using the differential equation at zero."""
from math import prod
from flint import arb, acb, ctx, fmpz_poly


def divided_difference():
    """Arbitrary polynomial index H and repeated integers among both sets of roots."""
    X = fmpz_poly([0, 1])
    def remainder(h, p):
        return h % (p if p[p.degree()] == 1 else -p)
    total = 0
    for r in range(3, 18):
        for s in range(2, r):
            # Integral roots including coincidences between A and C.
            for m in (1, 2, 7, 19):
                a = [((7*i+1) % m)-m//2 for i in range(r)]
                b = [((3*i+1) % m)-m//2 for i in range(s)]
                A = prod(X+x for x in a)
                C = prod(y-X for y in b)
                H = fmpz_poly([(-1)**i*(31+i*i) for i in range(r+s+5)])
                small = remainder(H, C)
                D = (H-small)//C
                assert C*D+small == H and small.degree() < s
                # Compute coefficients in Y of the universal divided difference.
                def push(h, d):
                    terms = []
                    for i in range(h.degree()):
                        q = fmpz_poly([h[j] for j in range(i+1, h.degree()+1)])
                        terms.append((-1)**i*remainder(q*d, A)[r-1])
                    return fmpz_poly(terms)
                assert remainder(push(H, 1)-push(C, D), C(-X)) == 0
                total += 1
    return total


def test(r, s, w):
    # Distinct small nonzero roots, separated across the two bundles.
    # The precision is deliberately large because the series on a decaying
    # ray has considerable cancellation.
    m = r-s
    a = [arb(2*j+1)/157 for j in range(r)]
    b = [arb(2*j+1)/113 for j in range(s)]
    x = [-p for p in a]
    rho = sum(a)+sum(b)
    A = lambda u: prod(u+t for t in a)
    C = lambda u: prod(t-u for t in b)
    Gamma = lambda u: prod((1+u+t).gamma() for t in a) * prod((1+t-u).gamma() for t in b)
    den = [prod(u-t for j, t in enumerate(x) if i != j) for i, u in enumerate(x)]
    pi = arb.pi()
    ip = acb(0, pi)
    gamma = [Gamma(t) for t in x]
    v = arb(w)**m
    N = 6*w+30

    def series(epsilon):
        # Fundamental matrix on the r restrictions for D F = -x F - eps*v*C <F>.
        data = []
        for i, u in enumerate(x):
            col = [arb(int(j == i)) for j in range(r)]
            moment = 1/den[i]
            for n in range(1, N+1):
                terms = [-epsilon*v*C(t)*moment/(n+t-u) for t in x]
                col = [z+t for z, t in zip(col, terms)]
                moment *= epsilon*v*C(u-n)/A(u-n)
                if n <= 3:
                    assert moment.overlaps(sum(z/d for z, d in zip(terms, den)))
            # Subsequent scalar ratios are bounded by q, decreasing for n >= N.
            q = v*(N+arb(1)/4)**s/(N-arb(1)/4)**r
            assert q < 1
            for j, t in enumerate(x):
                tail = v*abs(C(t)*moment)/((N+1-arb(1)/4)*(1-q))
                col[j] = v**(-u)*(col[j]+arb(0, tail.upper()))
            data.append(col)
        return lambda init: [sum(t*u for t, u in zip(row, init)) for row in zip(*data)]

    # The graph row on P is the degree < s interpolant on the b_j.
    first = series((-1)**(s-1))
    graph = []
    for label in range(s):
        phase = (2*label-s+1)*ip
        actual = first([g*(phase*t).exp() for g, t in zip(gamma, x)])
        h = [Gamma(t)*((phase-v.log())*t).exp() for t in b]
        for t, value in zip(x, actual):
            p = sum(z*prod((t-u)/(z0-u) for j, u in enumerate(b) if i != j)
                    for i, (z0, z) in enumerate(zip(b, h)))
            graph.append(abs(value/p-1))

    # Restriction of the pushed exceptional index includes the Euler class C.
    other = series((-1)**s)
    sat = other([g*(-s*ip*t).exp()*prod(1-(-2*ip*(u-t)).exp() for u in b)
                 for t, g in zip(x, gamma)])
    scale = ((2*ip)**s * (2*pi)**(arb(m-1)/2) / arb(m).sqrt() *
             (-ip*sum(b)-m*w).exp() * arb(w)**(rho+arb(m-1)/2))
    star = [abs(z/(C(t)*scale)-1) for t, z in zip(x, sat)]
    # The branch convention should give a sign after normalization.
    for k in range(-m, m+1):
        theta = (2*k+s)*ip/m
        eta = (-theta).exp()
        q2 = eta*(-eta)**(-s)*eta**(-r)/m
        norm2 = (-1)**s*m*q2*eta**(2*s)*(-(m-1)*theta).exp()
        assert norm2.contains(1) and abs(norm2-1) < arb(2)**(-300)
    assert all(x.rad() < arb(2)**(-130) for x in graph+star)
    return max(graph), max(star)


def run():
    ctx.prec = 1408
    print("exact divided differences", divided_difference())
    for r, s in [(3, 2), (4, 2), (4, 3), (5, 2), (5, 3), (5, 4),
                 (6, 2), (6, 3), (6, 4), (6, 5)]:
        small = test(r, s, 36)
        large = test(r, s, 72)
        assert large[0] < arb(1)/6000 and large[1] < arb(1)/200
        assert all(5*l < 3*t for t, l in zip(small, large))
        print("r", r, "s", s, "floor in billionths, graph and exceptional at 36 and 72",
              *[int((t*10**9).floor().unique_fmpz()) for t in small+large])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()

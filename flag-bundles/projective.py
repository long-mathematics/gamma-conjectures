"""Vertical and lifted base orders of split projective bundles."""
from fractions import Fraction as Q
from math import prod
from flint import acb, acb_mat, arb, ctx, fmpq

def cis(q):
    return acb(fmpq(q.numerator, q.denominator)).exp_pi_i()

def weights(n, remaining, lo=0):
    if not n:
        yield ()
    else:
        for i in range(lo, remaining//n+1):
            for w in weights(n-1, remaining-i, i):
                yield (i,)+w

def critical(m, a, eta, u):
    h = arb(2)**(-48)
    r, A = len(a), sum(a)
    def data(s, y):
        factors = [y-i*h*s for i in a]
        f = prod(factors)
        g = prod(v**i for i, v in zip(a, factors))
        t, b, w = [sum((i**j/v for i, v in zip(a, factors)), acb(0))
                   for j in range(3)]
        return (acb_mat([[s**m-g], [f-1]]),
                acb_mat([[m*s**(m-1)+h*g*w, -g*b], [-h*f*b, f*t]]))
    c, d = u.mid(), (eta+h*A*u/r).mid()
    rad = arb(2)**(-24)
    box = [acb(arb(0, z), arb(0, z)) for z in (rad, h*rad)]
    s, y = c+box[0], d+box[1]
    F, J = data(c, d)
    M = J.inv()
    K = acb_mat([[1, 0], [0, 1]])-M*data(s, y)[1]
    val = K*acb_mat([[box[0]], [box[1]]])-M*F
    assert all(box[i].contains_interior(val[i, 0]) for i in range(2))
    assert not s.contains(0) and all(not (y-i*h*s).contains(0) for i in a)
    return (m-A)*h*s+r*y

def check(m, a):
    r = len(a)
    theta = Q(1, 673)
    H = lambda z: (cis(theta)*z).real
    J = [k for k in range(-r, r) if abs(theta-Q(2*k, r)) < Q(1, 2)]
    K = [k for k in range(2*r) if abs(theta+1-Q(2*k, r)) < Q(1, 2)]
    assert J+K == list(range(J[0], J[0]+r))
    values = []
    for k in J+K:
        angle = Q(2*k, r)
        j = -k % r
        eta = cis(-angle)
        assert H(eta)*(1 if k in J else -1) > 0
        phase = sum((cis((angle+Q(2*j, r))*(l-Q(r-1, 2))) for l in range(r)),
                    acb(0))/r
        sign = (-1)**((r-1)*((k+j)//r))
        assert phase.contains(sign) and abs(phase-sign) < arb(2)**(-180)
        for i in range(m):
            u = cis((2*i-angle*sum(a))/m)
            values.append((H(critical(m, a, eta, u)), H(eta), H(u), k))
    values.sort(key=lambda x: x[0])
    assert len(values) == r*m
    for (x, y, z, k), (u, v, w, j) in zip(values, values[1:]):
        assert x < u and (y < v if k != j else z < w)
    return len(values)

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ctx.prec = 288
    total = 0
    for m in range(2, 9):
        cases = [check(m, (0,)+p) for r in range(2, 9)
                 for p in weights(r-1, m-1)]
        print('base dimension', m-1, 'bundles', len(cases), 'ordered values', sum(cases))
        total += sum(cases)
    print('total ordered split projective bundle values', total)

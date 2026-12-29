"""Test unequal center rates on blowups of products of projective spaces."""
from fractions import Fraction as Q
from itertools import product

from flint import acb, acb_mat, arb, ctx, fmpq

def cis(x):
    return acb(fmpq(x.numerator, x.denominator)).exp_pi_i()

def power(x, u):
    return x**fmpq(u.numerator, u.denominator)

def include(z, radii, a, b, r, s, h):
    """Apply the fixed-matrix Newton map to a closed complex box."""
    A, B = a+r, b+s
    def F(x, y, e):
        return acb_mat([[x**a*(x-e)**r-h**A],
                        [y**b*(y-e)**s-(17*h)**B],
                        [(x-e)**r*(y-e)**s-e]])

    def J(x, y, e):
        X, Y = x-e, y-e
        u = r*x**a*X**(r-1)
        v = s*y**b*Y**(s-1)
        w = r*X**(r-1)*Y**s
        l = s*Y**(s-1)*X**r
        return acb_mat([[u+a*x**(a-1)*X**r, 0, -u],
                        [0, v+b*y**(b-1)*Y**s, -v],
                        [w, l, -w-l-1]])

    c = [v.mid() for v in z]
    delta = [acb(arb(0, R), arb(0, R)) for R in radii]
    box = [p+q for p, q in zip(c, delta)]
    L = J(*c).inv()
    I = acb_mat([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    out = (I-L*J(*box))*acb_mat([[q] for q in delta])-L*F(*c)
    assert all(delta[i].contains_interior(out[i, 0]) for i in range(3))
    x, y, e = box
    assert all(not v.contains(0) for v in (x, y, e, x-e, y-e))
    return A*x+B*y-(r+s-1)*e

def check(a, b, r, s):
    A, B, m = a+r, b+s, r+s-1
    assert min(A, B) > m
    p, q = Q(A, a), Q(B, b)
    assert min(p, q) < max(p, q) < 2*min(p, q)
    h = arb(2)**(-480)
    theta = Q(1, 673)
    rot = cis(theta)
    H = lambda u: (u*rot).real
    records = []
    def record(z, radii, profile, keys):
        value = include(z, radii, a, b, r, s, h)
        records.append((H(value), tuple(map(H, profile)), keys))
    d = h*power(h, Q(1, 8))
    for i, j in product(range(A), range(B)):
        u, v = cis(Q(2*i, A)), 17*cis(Q(2*j, B))
        x, y = h*u, h*v
        record([x, y, x**r*y**s], [d, d, d*h**m], (0, A*u+B*v, 0), (None, (i, j), None))
    delta = power(h, (2*min(p, q)+max(p, q))/2)
    for k in range(-m, 2*m+1):
        alpha = Q(2*k+1, m)
        if min(abs(alpha-theta), abs(alpha-theta-1)) >= Q(1, 2):
            continue
        eta = cis(-alpha)
        for i, j in product(range(a), range(b)):
            u, v = cis((2*i+r*alpha)/a), cis((2*j+s*alpha)/b)
            x, y = power(h, p)*u, power(17*h, q)*v
            first, second = (a*u, b*v) if p < q else (b*v, a*u)
            record([x, y, -eta+(r*x+s*y)/m], [delta]*3,
                   (m*eta, first, second), (k, i, j) if p < q else (k, j, i))
    assert len(records) == A*B+m*a*b
    records.sort(key=lambda w: w[0])
    for (x, u, pkey), (y, v, qkey) in zip(records, records[1:]):
        assert x < y
        l = next(i for i in range(3) if pkey[i] != qkey[i])
        assert all(u[i].overlaps(v[i]) for i in range(l))
        assert u[l] < v[l]
    return len(records)

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ctx.prec = 2800
    cases = [(2, 3, 1, 1), (3, 2, 2, 1), (3, 4, 1, 2), (2, 4, 2, 2),
             (4, 5, 3, 2), (5, 4, 3, 3), (4, 5, 1, 3), (6, 4, 3, 4)]
    total = 0
    for x in cases:
        n = check(*x)
        print('factor ranks and codimensions', *x, 'strictly ordered enclosures', n)
        total += n
    print('unequal center rates', len(cases), 'total', total)

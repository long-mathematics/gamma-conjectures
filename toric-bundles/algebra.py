"""Exact regular traces and a double conifold value. Floating period diagnostics."""
from functools import cache
from itertools import product
from math import exp, fsum, lgamma, log, pi, sqrt

import sympy as sp


def regular(bounds, rules):
    """Monomial reductions in a rectangular basis, variable of priority last."""
    labels = list(product(*map(range, bounds)))
    n = len(labels)

    @cache
    def column(u):
        if u in labels:
            return sp.eye(n)[:, labels.index(u)]
        j = max(i for i in range(len(bounds)) if u[i] >= bounds[i])
        v = list(u)
        v[j] -= bounds[j]
        return sum((c*column(tuple(a+b for a, b in zip(v, w)))
                    for c, w in rules[j]), sp.zeros(n, 1))

    matrices = [sp.Matrix.hstack(*[column(tuple(a+b for a, b in zip(u, e)))
                                  for u in labels])
                for e in sp.eye(len(bounds)).tolist()]
    assert all(a*b == b*a for a in matrices for b in matrices)
    basis = [sp.prod(m**k for m, k in zip(matrices, u)) for u in labels]
    assert all(b[:, 0] == sp.eye(n)[:, j] for j, b in enumerate(basis))
    return matrices, basis


def check_trace(basis, reciprocal, top):
    n = len(basis)
    # Compare two linear functionals on the entire algebra.
    gram = sp.Matrix(n, n, lambda i, j: (basis[i]*basis[j]).trace())
    assert gram.det() and reciprocal.det()
    for m in basis:
        assert top*(m*reciprocal)[n-1, 0] == m.trace()


def threefold():
    c = sp.Rational(3125, 4096)
    # A^3=x^2=c-2Ax.  x=xi-2A.
    rhs = [(c, (0, 0)), (-2, (1, 1))]
    (a, x), basis = regular((3, 2), [rhs, rhs])
    I = sp.eye(6)
    assert a**3 == x**2 and x*(x+2*a) == c*I
    jac = 2*x+sp.Rational(10, 3)*a
    check_trace(basis, 3*a**2*jac, 1)
    z = x*a.inv()
    assert z**2 == a and z**3 == x
    u = 5*a+2*x
    v = sp.Symbol("v")
    f = (u-sp.Rational(125, 32)*I).charpoly(v).as_expr()
    assert sp.expand(65536*f-v**2*(65536*v**4+1273856*v**3+
                     9280000*v**2+31250000*v+48828125)) == 0
    assert len((u-sp.Rational(125, 32)*I).nullspace()) == 2
    assert sp.discriminant(z.charpoly(v).as_expr(), v) != 0
    for sign in (1, -1):
        w = 5*(-1+sign*sp.sqrt(5))/8
        assert sp.simplify(w**5*(w+2)-c) == 0
        assert sp.simplify(5*w**2+2*w**3-sp.Rational(125, 32)) == 0
        p = (z-w*I).nullspace()[0]
        # Normalize using evaluation of the basis monomials at this point.
        ev = sp.Matrix([w**(2*i+3*j) for i in range(3) for j in range(2)])
        p = p/(ev.dot(p))
        assert sp.simplify(p[5]-1/(2*w**6*(3*w+5))) == 0
    print("P2 bundle 6 traces, double value 125/32, both factor weights verified")


def mixed():
    # s^4=4xs, t^4=4(x+s-t)t, x(x+s-t)=1
    rules = [[(4, (1, 0, 1))],
             [(4, (0, 1, 1)), (4, (1, 1, 0)), (-4, (0, 2, 0))],
             [(1, (0, 0, 0)), (-1, (1, 0, 1)), (1, (0, 1, 1))]]
    (s, t, x), basis = regular((4, 4, 2), rules)
    y = x+s-t
    assert s**4 == 4*x*s and t**4 == 4*y*t and x*y == sp.eye(32)
    jac = x+y+(s+t)/3
    check_trace(basis, (4*s**3-4*x)*(4*t**3-4*y)*jac/4, 4)
    print("Q3 x Q3 bundle 32 traces, reduced divisor algebra, top integral 4")


def estimate(t, bound):
    # Exact Fourier projection of the finite truncation, with exponential
    # rescaling before evaluation. Floating point, no tail certification.
    a = 4**(1/3)
    base = [exp(lgamma(2*j+1)-5*lgamma(j+1)+3*j*log(t)-3*a*t)
            for j in range(bound)]
    fiber = [exp(j*log(t)-lgamma(j+1)-t) for j in range(bound)]
    # Sum of squares of the coefficients of the product of two series.
    return t**3.5*fsum(fsum(base[i]*fiber[j-i] for i in
                     range(max(0, j-bound+1), min(bound, j+1)))**2
                     for j in range(2*bound-1))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    threefold()
    mixed()
    C = 1/(6*(2*pi)**3.5*sqrt(2+2*4**(1/3)/3))
    print(f"predicted scalar constant {C:.11f}")
    for t in (24, 96, 384, 1536):
        b = 2*t+100
        val = estimate(t, b)
        assert abs(estimate(t, b+120)/val-1) < 1e-11
        assert 0 < val/C-1 < 0.45/t
        print(f"t {t} ratio {val/C:.8f}")

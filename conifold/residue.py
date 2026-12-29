"""Numerical transport of the twice differentiated J transform, with a real pole in the way.

Truncations and midpoint steps are deliberate. These are controls, not certificates.
"""
from flint import arb, acb, arb_series, acb_mat, ctx

ctx.prec = 256
dim = 6
degree = (0, 1, 1, 2, 2, 3)
I = acb_mat(dim, dim)
for i in range(dim):
    I[i, i] = 1
zero = I*0


def col(M, j):
    return acb_mat(dim, 1, [M[i, j] for i in range(dim)])


def matrix(*cols):
    return acb_mat([list(v) for v in cols]).transpose()


def apply_nil(series, Z):
    assert (Z*Z*Z*Z).contains(zero)
    M = zero
    for j in reversed(range(4)):
        M = M*Z+I*series[j]
    return M


unit, H, Y, H2, HY, pt = (col(I, j) for j in range(dim))
E = Y-2*H
h = matrix(H, H2, HY, unit*0, pt, unit*0)
y = matrix(Y, HY, 2*HY, pt, 2*pt, unit*0)
rho = h+2*y
mu = acb_mat(dim, dim)
for j, m in enumerate(degree):
    mu[j, j] = arb(m)-arb("1.5")
gam = arb_series([1, 1], 4).gamma()
gamma = (apply_nil(gam, h)**3*apply_nil(gam, y)*apply_nil(gam, y-2*h)*unit).mid()


def ring(c):
    # First the quantum monomial basis, then the classical basis.
    X = matrix(H, H2, HY, c*unit-2*HY+4*H2, pt, c*E)
    V = matrix(Y, HY, 2*HY+c*unit, pt, 2*pt+c*H, 2*c*E+c*H2)
    Z = V-2*X
    assert (X*V-V*X).contains(zero)
    assert (X*X*X-Z*Z).contains(zero) and (V*Z-I*c).contains(zero)
    R = matrix(unit, H, Y, H2-E, HY, pt)
    return R*(X+2*V)*R.inv()


def initialize(A, c, start, terms):
    # Integrate t^2 M(t) at lambda = start by its expansion at t=0.
    U = zero
    L = zero
    nm = arb_series([arb("1.5"), 1], 4)
    factor = nm.gamma()*(-start.log()*nm).exp()
    exp_tau = apply_nil((arb_series([0, 1], 4)*c.log()).exp(), y)
    inverses = {}
    for k in range(-3, terms):
        V = U*A
        cols = []
        for j, d in enumerate(degree):
            l = k+d
            if l < 0:
                cols.append(unit*0)
            elif not l:
                cols.append(col(I, j))
            else:
                if l not in inverses:
                    inverses[l] = (rho+l*I).inv()
                cols.append(inverses[l]*col(V, j))
        U = matrix(*cols)
        L += apply_nil(factor, rho)*U
        factor = factor*(nm+k+3)/start
    return (exp_tau*L).mid()


def transport(A, L, roots, start, dest, terms, fraction):
    z = acb(start)
    steps = 0
    for goal in dest:
        while True:
            radius = min(float(abs(z-v)) for v in roots)
            delta = goal-z
            length = float(abs(delta))
            done = length <= fraction*radius
            if not done:
                delta *= fraction*radius/length
            M = (I*z-A).inv()*delta
            term = L
            for k in range(terms):
                term = term*(mu-(3+k)*I)*M/(k+1)
                L += term
            L = L.mid()
            steps += 1
            z = (z+delta).mid()
            if done:
                break
            assert steps < 500
    return L, steps


def maxabs(A):
    return max(float(abs(x)) for x in A)


def check(q):
    c = arb(q)
    A = ring(c)
    roots = A.eig()
    assert len(roots) == 6 and all(float(x.rad()) < 1e-45 for x in roots)
    reals = sorted([x.real.mid() for x in roots if 0 in x.imag])
    assert len(reals) == 2
    # Positive critical point from the separate equation z=u^3, x=u^2.
    lo, hi = arb(0), arb(2)
    for _ in range(180):
        u = (lo+hi)/2
        if u**5*(u+2) < c:
            lo = u
        else:
            hi = u
    pos = 5*u*u+2*u**3
    T, other = sorted(reals, key=lambda a: float(abs(a-pos)))
    assert abs(T-pos) < arb("1e-45")
    P = I
    for a in roots:
        if abs(a-T) > arb("1e-40"):
            P = P*(A-I*a)/(T-a)
    g = P[5, 0].real
    assert g > 0
    refs = []
    other_refs = []
    for side, level, terms, frac in [(1, "0.31", 96, 0.38), (-1, "0.47", 118, 0.32)]:
        start = arb(16)
        L = initialize(A, c, start, terms)
        eps = acb(0, arb("1e-17")*side)
        lift = acb(0, arb(level)*side)
        path = [start+lift, T+lift, T+eps]
        result, steps = transport(A, L, roots, start, path, terms, frac)
        a = col(result, 0)*eps**3/2
        C = a[0, 0]
        assert C.real > 0 and abs(C.imag) < arb("1e-13")
        assert maxabs(a/C-gamma) < 1e-12
        assert abs(g/((2*arb.pi())**3*C*C)-1) < arb("1e-12")
        refs.append((a, steps))
        if T < other:
            W, _ = transport(A, L, roots, start,
                             [start+lift, other+lift, other+eps], terms, frac)
            peak = col(W, 0)*eps**3/2
            assert abs(peak[0, 0]) < arb("1e-13")
            assert abs(peak[2, 0]) > arb("1e-4")
            # Divisor sequence for O_E(-H), divided by 2 pi i
            def ch(B):
                return apply_nil((arb_series([0, 1], 4)*arb.pi()*2).exp(), acb(0, 1)*B)
            sheaf = (ch(-h)-ch(h-y))*gamma/acb(0, 2*arb.pi())
            assert maxabs(peak/peak[2, 0]-sheaf) < 1e-12
            other_refs.append(peak)
    if other_refs:
        assert maxabs(other_refs[0]-other_refs[1]) < 1e-12
    assert maxabs(refs[0][0]-refs[1][0]) < 1e-12
    print(f"q2 {q} T {float(T):.9f} other {float(other):.9f} "
          f"C {float(C.real):.10f} steps {refs[0][1]} {refs[1][1]}")


for q in ["1/64", "1/8", "1"]:
    check(q)

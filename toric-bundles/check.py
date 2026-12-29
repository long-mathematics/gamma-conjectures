"""Separate quadratures and series checks. No quadrature or truncation certificates."""
from cmath import exp as cexp
from math import exp, fsum, lgamma, log, pi
from flint import arb, ctx

ctx.prec = 272
# F1 has rays (1,0),(0,1),(-1,1),(0,-1).
D = ((1, 0), (0, 1), (1, 0), (1, 1))
base = tuple(map(arb, ("6/5", "4/7", "7/8", "3/4")))


def solve(C, x):
    (a, b), (c, d) = (D[i] for i in C)
    s = a*d-b*c
    assert abs(s) == 1
    u, v = (d*x[0]-b*x[1])*s, (a*x[1]-c*x[0])*s
    return u, v, u, u+v


def fixed_points(p, z, cutoff):
    total = arb(0)
    abs_sum = arb(0)
    for a in range(4):
        sigma = (a, (a+1) % 4)
        C = [i for i in range(4) if i not in sigma]
        shift = solve(C, [p[i] for i in C])
        prefactor = arb(1)
        tables = []
        for i in range(4):
            prefactor *= base[i]**shift[i]
            q = p[i]-shift[i]
            row = {0: arb(1) if i in C else z**q*q.gamma()}
            for k in range(2*cutoff):
                row[k+1] = row[k]*base[i]/(z*(q-k-1))
                if i in sigma:
                    row[-k-1] = row[-k]*z*(q+k)/base[i]
            tables.append(row)
        part = arb(0)
        for j in range(cutoff):
            for k in range(cutoff):
                n = solve(C, [j, k])
                term = prefactor
                for row, h in zip(tables, n):
                    term *= row[h]
                part += term
                abs_sum += abs(term)
        total += part
    assert total.is_finite() and total > 0
    return float(total), float(abs_sum/total)


def quadrature(p, z, steps):
    # Direct two-dimensional exponential integral in the two original log variables.
    A, B, C, D4 = map(float, base)
    r, s, t, h = map(float, p)
    inv = 1/float(z)
    pref = A**r*B**s*C**t*D4**h
    grid = [(i/steps, exp(i/steps)) for i in range(-7*steps, 7*steps+1)]
    return pref*fsum(exp((r-t)*u+(s+t-h)*v
                         -inv*(A*x+B*y+C*y/x+D4/y))
                     for u, x in grid for v, y in grid)/steps**2


for scale, shifts, z_ in [(1, (0, 0, 0, 0), "6/5"),
                          (7, (1, -1, 2, 0), "9/10"),
                          (10**9, (0, 0, 0, 0), "13/10"),
                          (10**8, (-1, 2, 1, 0), "11/10")]:
    p = tuple(arb(u)/27/scale+v for u, v in zip([7, -3, 11, 14], shifts))
    z = arb(z_)
    value, cancellation = fixed_points(p, z, 66)
    trial, _ = fixed_points(p, z, 48)
    assert abs(trial/value-1) < 1e-13
    for steps in (17, 28):
        assert abs(quadrature(p, z, steps)/value-1) < 5e-13
    print(f"F1 scale {scale} integral {value:.10f} "
          f"absolute series / sum above 10^{int(log(cancellation, 10))}")


def mixed_period(t, bound):
    # Quotient of O(H1-H2) + O over Q3 x Q3, curve degrees j,k,d.
    # k1=d-j+k, k2=d.
    w = log(t)
    q = [lgamma(2*j+1)-5*lgamma(j+1)+3*j*w for j in range(bound)]
    f = [d*w-lgamma(d+1) for d in range(2*bound)]
    return fsum(exp(q[j]+q[k]+f[d-j+k]+f[d])
                for j in range(bound) for k in range(bound)
                for d in range(max(0, j-k), bound))


def mixed_circle(t, samples, bound):
    # Project the shifted base periods by Fourier averaging.
    q = [1.]
    for j in range(1, bound):
        q.append(q[-1]*t**3*(2*j)*(2*j-1)/j**5)
    def value(k):
        root = cexp(2j*pi*k/samples)
        series = sum(c*root**i for i, c in enumerate(q))
        return exp(2*t*root.real)*abs(series)**2
    return fsum(value(k) for k in range(samples))/samples


for t, bound in [(0.75, 30), (3, 55), (9, 90), (24, 145)]:
    a = mixed_period(t, bound)
    b = mixed_circle(t, 401, bound+20)
    assert abs(a/b-1) < 5e-13
    rate = 2+6*4**(1/3)
    print(f"mixed signs t = {t} normalized {t**3.5*a*exp(-t*rate):.11f}")

"""Two ball evaluations of the same continued reciprocal Gamma integral."""
from math import factorial, prod
from flint import acb, arb, ctx
I = acb(0, 1)


def hankel(p, q, z):
    # F(h) = h^a/a - h. The real saddle is h=1, F*=1/a-1.
    a = arb(p) / q
    delta = arb(1)/4
    b = arb(1)/5
    angle = arb.pi() + delta
    stop = 20*arb(2).log()

    def form(w, dw):
        return ((w.exp() - (a*w).exp()/a)/z + w).exp() * dw

    def lower(t, analytic):
        return form(t - I*delta*(1-(-t).exp()), 1 - I*delta*(-t).exp())

    def upper(t, analytic):
        return form((I-b)*t, I-b)

    def outer(t, analytic):
        return form(t + I*angle, 1)

    # All integrands are entire in the path variable.
    raw = (-acb.integral(lower, 0, stop) + acb.integral(upper, 0, angle)
           + acb.integral(outer, -b*angle, stop))
    # For |h|=R>=2^20 both ends have Re(h/z)<-R/6.
    # |h^a/a|<=3R^(3/4)<=3R/32. Both |dh/dR|<=2.
    # The sum of omitted tails is therefore <=64 exp(-2^20/16).
    tail = arb(0, arb(2)**-500)
    return (raw + acb(tail, tail))/(2*I*arb.pi()*z)


def series(p, q, phi):
    # Expand exp(-h^a/(az)), then use reciprocal Gamma term by term.
    # Skip multiples of q, whose reciprocal Gamma vanishes.
    a = arb(p)/q
    total = acb(0)
    for r in range(1, q):
        k = r
        term = ((-1/a)**k * ((a-1)*k*phi*I).exp()
                * (-a*k).rgamma()/factorial(k))
        while True:
            total += term
            ratio = ((-1/a)**q * (-1)**p * ((p-q)*phi*I).exp()
                     * prod(a*k+j for j in range(1, p+1))
                     / prod(k+j for j in range(1, q+1)))
            term *= ratio
            k += q
            # At index k>=32 and all subsequent indices an upper bound is
            # (1/(a(k+1)))^(q-p) (1+(q-1)/(k+1))^p < 1/2.
            if k >= 32 and abs(term) < arb(2)**-140:
                tail = arb(0, 2*abs(term).upper())
                total += acb(tail, tail)
                break
            assert k < 2000
    return total


if __name__ == "__main__":
    ctx.prec = 200
    for p, q in [(1, 3), (1, 2), (2, 3), (3, 4)]:
        for shift in [-1, 0, 1]:
            phi = arb.pi()/2 + arb(shift)/64
            z = (I*phi).exp()
            a, b = hankel(p, q, z), series(p, q, phi)
            assert a.overlaps(b) and abs(a-b) < arb(2)**-95
            if (p, q) == (1, 2):
                closed = (-1/z).exp()/(arb.pi()*z).sqrt()
                assert a.overlaps(closed) and b.overlaps(closed)
        print(f"{p}/{q} integral agrees with series at pi/2 and pi/2 +/- 1/64")

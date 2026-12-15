"""Independent finite and analytic checks for the Grassmannian fiber lemma.

The scalar tests evaluate the convergent small-T residue series at nonzero,
distinct complex parameters, using 250 decimal digits. This is a diagnostic,
not a proof of asymptotic error bounds. Requires mpmath.
"""
import cmath
from itertools import combinations
from math import comb, pi
from mpmath import mp


def check_windows():
    seen = 0
    for r in range(2, 11):
        for k in range(1, r):
            n = k * (k - 1) // 2
            theta = .035
            window = [j for j in range(-2 * r, 2 * r)
                      if abs(theta + (k - 1 + 2 * j) * pi / r) < pi]
            assert len(window) == r
            parts = set()
            for js in combinations(window, k):
                part = tuple(max(window) - j - k + a
                             for a, j in enumerate(js, 1))
                assert list(part) == sorted(part, reverse=True)
                assert part[0] <= r-k and part[-1] >= 0
                parts.add(part)
                roots = [cmath.exp(1j * (k - 1 + 2 * j) * pi / r)
                         for j in js]
                # Complete symmetric polynomial h_(r-k) of the subset.
                h = [1] + [0] * (r-k)
                for root in roots:
                    for i in range(1, len(h)):
                        h[i] += root * h[i-1]
                ell = (2j * pi / r) * (n + sum(js))
                assert abs(h[-1] - cmath.exp(-ell)) < 1e-9
                seen += 1
            assert len(parts) == comb(r, k)
    print(f"{seen} subset, window and Seidel logarithm checks passed.")


def projective_error(r, angle, radius):
    # The shifted Mellin poles -u_i-m give independent convergent _0F_(r-1)
    # series. Use the lifted logarithm explicitly even past the negative ray.
    u = [mp.mpc(mp.mpf(i+1)/70, (-1)**i * mp.mpf(i+2)/140)
         for i in range(r)]
    log_t = mp.log(radius) + mp.j * angle
    t = mp.exp(log_t)
    d = r - 1
    rows = [mp.mpc(0)] * r
    for i in range(r):
        g = mp.exp(r * u[i] * log_t) * mp.fprod(
            mp.gamma(u[j]-u[i]) for j in range(r) if i != j)
        for m in range(1, 11 * radius + 1):
            root = 1 - m - u[i]
            power = g
            for a in range(r):
                rows[a] += power
                power *= root
            g *= (-1)**r * t**r / mp.fprod(m + u[i] - b for b in u)
        assert abs(g) < mp.mpf('1e-210')
    elementary = [mp.fsum(mp.fprod(v) for v in combinations(u, i))
                  for i in range(r)]
    errors = []
    for a in range(r):
        coeff = mp.fsum(elementary[i] * rows[d-a-i] for i in range(r-a))
        fac = mp.exp((a-mp.mpf(d)/2-sum(u))*log_t + r*t)
        fac *= mp.sqrt(r/(2*mp.pi)**d)
        errors.append(abs(fac*coeff-1))
    return max(errors)


def check_sectors():
    mp.dps = 250
    for r in range(2, 6):
        angles = [0, mp.pi/2, mp.pi, mp.pi + mp.pi/(2*r),
                  -mp.pi - mp.pi/(2*r)]
        errs = [[projective_error(r, angle, radius) for radius in (18, 36)]
                for angle in angles]
        ratio = max(b/a for a,b in errs)
        upper = max(b for _,b in errs)
        print(f"r={r}, 5 rays, maximum normalized error at 36 is "
              f"{float(upper):.7f}, largest 36/18 ratio {float(ratio):.5f}.")
        assert ratio < .6 and upper < .08


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check_windows()
    check_sectors()

"""Bracket a few transitions by independent spectral isolation at rational c."""
from functools import lru_cache
from math import gcd
from check import spectrum, fmpq


@lru_cache(maxsize=None)
def sides(params, c):
    values = spectrum(*params, c)
    con = [w for w in values if all(
        0 in z.imag and z.real > 0 for z in w[:3])]
    assert len(con) == 1
    T = con[0][3].real
    # The common rotations of the positive triple are detected by the
    # ratio y/x. They have to be omitted in modulus tests.
    ratio = con[0][1]/con[0][0]
    competitors = [w for w in values if not (w[1]/w[0]).overlaps(ratio)]
    a, b, p, h = params
    assert len(values)-len(competitors) == gcd(h, p+b)
    def compare(function):
        vals = [function(w[3]) for w in competitors]
        if any(z > T for z in vals):
            return False
        assert all(z < T for z in vals), (params, c)
        return True
    return compare(lambda z: z.real), compare(abs)


def wall(params, i):
    a, b, p, h = params
    if i == 0 and a*b % 2 and h <= 2:
        return '0'
    scale = 10**10+19
    hi = scale
    while not sides(params, fmpq(hi, scale))[i]:
        hi *= 2
    lo = 0
    while hi-lo > 1:
        mid = (lo+hi)//2
        if sides(params, fmpq(mid, scale))[i]:
            hi = mid
        else:
            lo = mid
    assert lo > 0
    assert not sides(params, fmpq(lo, scale))[i]
    assert sides(params, fmpq(hi, scale))[i]
    lo = lo*10**10//scale
    hi = -((-hi)*10**10//scale)
    def show(n):
        return f'{n//10**10}.{n%10**10:010d}'
    return f'({show(lo)}, {show(hi)})'


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    for params in [(a, 1, 1, 1) for a in range(1, 6)] + [
            (2, 1, 1, 3), (2, 1, 2, 1), (1, 2, 2, 2), (1, 1, 1, 3)]:
        print(params, wall(params, 0), wall(params, 1), flush=True)

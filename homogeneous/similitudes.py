"""Check middle-plane and spin normalizations for line-valued forms."""
from itertools import product

from flint import fmpz_mat
from rootdata import Quotient, cartan


def quadric(m):
    X = Quotient('D', m, 1)
    r = 2*m-2
    assert X.r == X.dim == r
    H = X.A/r
    assert H*r == X.A
    n = X.hdim
    I = (H**0)
    def col(i):
        return fmpz_mat(n, 1, [int(i == j) for j in range(n)])
    e = col(0)
    eps = (-1)**(m-1)
    l, t = [j for j, h in enumerate(X.h) if h == m-1]
    L, T = col(l), col(t)
    assert X.dual[l] == (l if eps > 0 else t)
    v = eps*(L-T)
    assert v[X.dual[l], 0] == 1 and v[X.dual[t], 0] == -1
    assert H**(m-1)*e == L+T and (H*v).is_zero()
    point = H**r/2-I
    assert 2*(point+I) == H**r
    assert point*e == col(n-1) and point**2 == I
    C = fmpz_mat([(H**j*e).entries() for j in range(r+1)]+[v.entries()]).transpose()
    # v*1=v, v*p^j=0 for j>=1, v*v=4(-1)^m e_circle.
    V = fmpz_mat(n, n)
    for j in range(n):
        V[j, 0] = v[j, 0]
        V[j, n-1] = -eps*2*(e[j, 0]-col(n-1)[j, 0])
    V, den = (V*C.inv()).numer_denom()
    assert den == 1
    assert V*e == v and H*V == V*H == fmpz_mat(n, n)
    assert V**2 == -2*eps*(I-point)
    half = (H**(m-1)+eps*V)/2
    opposite = (H**(m-1)-eps*V)/2
    assert half*e == L and opposite*e == T
    assert half*opposite == point**((m+1) % 2)
    assert half**2 == point**(m % 2) and half*point == opposite
    # In twice-degree coordinates the central values are fourth roots of 1.
    count = 0
    for parity in (0, 1):
        for signs in product((-1, 1), repeat=m):
            for idx in range(m+1):
                x = [parity*s+2*int(i == idx) for i, s in enumerate(signs)]
                units = sum((k-parity)//2 for k in x)
                plus = (m*parity+2*units) % 4
                minus = ((m+2)*parity+2*units) % 4
                assert (sum(x)-plus) % 4 == (sum(x)-2*x[-1]-minus) % 4 == 0
                assert all((k-parity) % 2 == 0 for k in x)
                count += 1
    print('D', m, 'ruling sign', eps, 'fourth-root exponents', m % 4, (m+2) % 4,
          'cocharacters checked', count)


def exceptional(n, expected):
    M = fmpz_mat(cartan('E', n)).inv()
    b = [M[0, j-1]/M[0, 0] for j in (n, 2, 3)]
    assert [4*y for y in b] == expected
    assert 2*b[0] == 1
    print('E', n, 'central weights', *b)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    exceptional(6, [2, 3, 5])
    exceptional(7, [2, 4, 6])
    for m in range(4, 13):
        quadric(m)

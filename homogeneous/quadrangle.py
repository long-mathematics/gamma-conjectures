"""The zero fibre, the marked S_{1,0} form and two braid comparisons for D7/P4."""
from contextlib import redirect_stdout
from io import StringIO
import json

import sympy as sp
from flint import fmpz_mat

from fold import space, parts
from sector_checks import HERE, read, backwards, forward, unitriangular


def zero():
    with redirect_stdout(StringIO()):
        X = space('D74')
        A, B = parts(X)
    assert (A.hdim, A.m, A.s) == (400, 13, 43)
    assert (B.hdim, B.m, B.s) == (160, 7, 17)
    assert all(P.hdim-sum(a.rank() for a in P.Ar) == P.m for P in (A, B))
    print('zero multiplicity and nullity by parity', A.m, B.m)
    a, b, c, z = sp.symbols('a b c z')
    # c_i at Delta_1 = 0 from the linear recurrence, including the q correction.
    C = [sp.Integer(1)]
    for n in range(1, 10):
        C.append(sp.expand(sum(v*C[n-k] for k, v in ((2, -a), (3, b), (4, -c))
                               if k <= n) + 2*(n == 9)))
    eqs = [c*z]
    for d in (6, 8, 10, 12):
        eqs.append(sp.expand(sum((-1)**i*C[i]*C[d-i] for i in range(10)
                                 if 0 <= d-i < 10) + (z**2 if d == 6 else 0)))
    f = a**5-4*a**3*c+3*a*c**2+c*z**2
    jac = [sp.diff(f, i) for i in (a, c, z)]
    assert [sp.expand(p.subs(b, 0)) for p in eqs[:3]] == [
        jac[2]/2, jac[1], jac[0]]
    J = sp.groebner(jac, z, c, a, domain=sp.QQ)
    assert all(J.reduce(p.subs(b, 0))[1] == 0 for p in eqs)
    assert sorted(p.LM(order=J.order).exponents for p in J.polys) == sorted([
        (2, 0, 0), (1, 1, 0), (1, 0, 4), (0, 2, 0), (0, 1, 3), (0, 0, 7)])
    # 7 powers of a, 3 times c, 4 times z. The six other points.
    assert [sp.expand(p.subs({a: 0, c: 0})) for p in eqs] == [
        0, z**2+b**2, 0, 0, -b**4-4*b]
    x, w = sp.symbols('x w')
    g = x**2*w+a**3*w+a*w**2+sp.Rational(3, 2)*x**2*a**2
    assert sp.expand(3*f.subs({c: a**2+2*w/3, z: sp.sqrt(2)*x})-4*g) == 0
    print('zero fibre Jacobi length 14 and six fields, S_1,0 parameter 3/2')


def standard():
    # Gauss--Hertling, arXiv:1710.03507v1, section 5.2, q=0 by section 6.
    I = sp.eye(14)
    a, b, c, d, e, f, g, h, i, j, k, l, m, n = I.columnspace()
    T = sp.Matrix.hstack(-a-b+c+d+e+f, a+b+i+l, -a-f+g+h, b-f+g+i, b-f+g+l,
                         a-2*b+c+d+e+3*f-2*g, -2*b+c+d+e+2*f-g, -c-h,
                         j, k, -d-i-j-k, m, n, -e-l-m-n)
    S = sp.eye(14)
    for r in reversed(range(14)):
        for s in range(r+1, 14):
            S[r, s] = -(S[s, :]*T[:, r])[0]
    assert S*T == -S.T
    assert (S+S.T).det() == 20
    K = sp.Matrix.hstack(*(S-S.T).nullspace())
    assert K.shape == (14, 2) and K.extract([7, 8], [0, 1]) == sp.eye(2)
    assert all(q.is_Integer for q in K) and K.T*S*K == 5*sp.eye(2)
    assert T*K == -K
    print('Seifert symmetrization determinant 20, minus-one restriction 5 I_2')
    return fmpz_mat([[int(v) for v in row] for row in S.tolist()])


def compare():
    obj = json.loads((HERE/'sectors/D7P4.json').read_text())
    Z = read(560, obj['center'], 20)
    E = Z.transpose()*read(560, obj['euler'], 560)*Z
    unitriangular(E)
    ids = [i for i in range(20) if any(E[i, j] or E[j, i]
                                      for j in range(20) if i != j)]
    assert sorted(set(range(20))-set(ids)) == [4, 5, 11, 12, 13, 14]
    R = fmpz_mat([[E[i, j] for j in ids] for i in ids])
    S = standard()
    V = fmpz_mat([row[::-1] for row in S.transpose().tolist()[::-1]])
    moves = json.loads((HERE/'sectors/quadrangle.json').read_text())
    for G, data, length in zip([R, V], moves, [86, 76], strict=True):
        word = data['word']
        assert len(word) == length and all(1 <= abs(j) <= 13 for j in word)
        T = fmpz_mat(data['iso'])
        assert abs(T.det()) == 1 and T.transpose()*G*T == S
        signs = backwards(G, T, word)
        forward(G, T, word, signs)
        print('moves', length, 'negative', signs.count(-1), 'verified both ways')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    zero()
    compare()

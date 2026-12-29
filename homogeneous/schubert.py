"""Compute the projected reference directly from dual Schubert sheaves."""
from functools import cache
from math import factorial
import json
from pathlib import Path
import sys

from flint import fmpz_mat, fmpz_poly
from basis import dot, space, evaluation, sparse, status, exact
from seeds import restore


def restrictions(X):
    """One fixed point at a time. Polynomial variable x, torus value 1+x."""
    f = X.dim
    one = fmpz_poly([1])
    move = []
    for i in X.I:
        move.append([(X.at[X.reflect(v, i)], False) if v[i] > 0
                     else (None, v[i] < 0) for v in X.W])

    @cache
    def power(a):
        c = [1]
        for j in range(f):
            c.append(c[-1]*(-a-j)//(j+1))
        return fmpz_poly(c)

    for w in X.W:
        word = X.words[w]
        vals = {0: one}
        for j in reversed(range(len(word))):
            i = word[j]
            b = dot(X.torus, X.act(word[:j], X.alpha[i]))
            assert b > 0
            t = power(b)
            out = {}
            for p, a in vals.items():
                k, descent = move[i][p]
                if descent:
                    out[p] = (a*t).truncate(f+1)
                else:
                    out[p] = a
            for p, a in vals.items():
                k = move[i][p][0]
                if k is not None:
                    out[k] = out.get(k, fmpz_poly()) + (a*(one-t)).truncate(f+1)
            vals = out
        assert max(vals) == X.at[w]
        assert all(a[X.h[k]] and all(not a[h] for h in range(X.h[k]))
                   for k, a in vals.items())
        yield vals


def moments(X, E, D, den):
    # (t d/dt)^h at t=1 on (t-1)^j is j! S(h,j).
    coeff = [[1]]
    for h in range(1, X.dim+1):
        v = coeff[-1]+[0]
        coeff.append([0]+[j*(v[j]+v[j-1]) for j in range(1, h+1)])
    A = fmpz_mat([row+[0]*(X.dim+1-len(row)) for row in coeff])
    data = [[] for _ in coeff]
    for i, vals in enumerate(restrictions(X)):
        assert vals[i][X.h[i]] == (-1)**X.h[i]*E[i, i]
        a = fmpz_mat(X.dim+1, X.hdim)
        for k, p in vals.items():
            for d in range(X.h[k], X.dim+1):
                a[d, k] = p[d]
        for h, row in enumerate((A*a).tolist()):
            data[h].append(row)
    rows = D.tolist()
    out = []
    for d, v in enumerate(data):
        part = fmpz_mat([row for i, row in enumerate(rows) if X.h[i] == d])
        a = part*fmpz_mat(v)
        v.clear()
        b = a/den
        assert b*den == a
        out.extend(b.tolist())
    C = fmpz_mat(out)
    assert C.is_lower_triangular()
    assert all(C[i, i] == (-1)**d*factorial(d) for i, d in enumerate(X.h))
    return C


def compute(X, folder):
    E, D, den = evaluation(X)
    C = moments(X, E, D, den)
    status(X.name, 'dual Schubert characters')
    G, L, rep = exact(X, E, D, den, C)
    assert (-1)**X.dim*G*(L.inv(integer=True)**X.r) == G.transpose()
    name = folder/(X.name+'.ref')
    if name.exists():
        A, B, R = restore(X, folder)
        assert G == A and L == B and rep == R
        status(X.name, 'Euler, twist and Chern moments agree')
    else:
        name.write_text(json.dumps(dict(euler=sparse(G), twist=sparse(L), moments=sparse(rep)),
                                   separators=(',', ':')))
        status(X.name, 'saved reference')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    folder = Path(sys.argv[1])
    folder.mkdir(exist_ok=True, parents=True)
    for name in sys.argv[2:]:
        compute(space(name), folder)

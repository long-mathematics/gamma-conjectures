"""Resolve double outgoing blocks by a diagram involution and lattice exclusion."""
import argparse
import json
from math import gcd
from pathlib import Path

from flint import acb_mat, arb, ctx, fmpz_mat
from seeds import space, angles, calibration, infinity, sparse, status
from geometry import Space
from spectrum import setup, cis
from rays import prepare, execute, columns
from assemble import extract


def symmetry(X):
    if X.kind == 'E':
        assert X.n == 6 and X.k in (2, 4)
        p = [5, 1, 4, 3, 2, 0]
    else:
        assert X.kind == 'D' and X.k <= X.n-2
        p = [*range(X.n-2), X.n-1, X.n-2]
    assert all(X.C[i][j] == X.C[p[i]][p[j]] for i in X.I for j in X.I)
    d = [X.at[tuple(w[i] for i in p)] for w in X.W]
    for i, j in enumerate(d):
        assert d[j] == i and d[X.dual[i]] == X.dual[j] and X.h[i] == X.h[j]
        assert all(X.A[i, a] == X.A[j, b] for a, b in enumerate(d))
    return d


class Part:
    profile = Space.profile

    def __init__(self, X, d, sign):
        self.sector_angles = lambda: angles(X)
        self.r, self.n, self.k, self.dim = X.r, X.n, X.k, X.dim
        self.name = X.name + ('-plus' if sign == 1 else '-minus')
        I = [i for i, j in enumerate(d) if i < j or i == j and sign == 1]
        self.hdim = len(I)
        self.h = [X.h[i] for i in I]
        at = {v: j for j, i in enumerate(I) for v in (i, d[i])}
        self.dual = [at[X.dual[i]] for i in I]
        self.inc = R = fmpz_mat(X.hdim, self.hdim)
        for j, i in enumerate(I):
            R[i, j] = 1
            R[d[i], j] = sign
        self.A = A = fmpz_mat([row for i, row in enumerate((X.A*R).tolist()) if i in I])
        assert R*A == X.A*R
        rows = R.tolist()
        J = fmpz_mat([rows[j] for j in X.dual])
        form = R.transpose()*J
        self.dual_weights = [form[j, t] for j, t in enumerate(self.dual)]
        assert all(self.dual_weights)
        assert all(not x or i == self.dual[j] for j, row in enumerate(form.tolist())
                   for i, x in enumerate(row))
        assert form*A == A.transpose()*form
        self.blocks = b = [[i for i, h in enumerate(self.h) if h % X.r == j]
                           for j in range(X.r)]
        self.Ar = [fmpz_mat([[A[i, j] for j in rows] for i in b[(t+1) % X.r]])
                   for t, rows in enumerate(b)]
        self.cyclic_input = [3**j for j in range(len(b[0]))]
        self.P, self.m = self.profile(True)
        self.s = self.P.degree()
        assert self.s > 0 and self.P.gcd(self.P.derivative()).degree() == 0
        nullity = self.hdim - sum(a.rank() for a in self.Ar)
        if nullity != self.m:
            # Exactly one chain of length two, from residue 0 to residue 1.
            assert self.m == nullity+1 and len(b[0]) == len(b[1]) == self.s+1
            a, c = self.Ar[:2]
            assert a.rank() == a.ncols() and c.rank() == self.s
            V, count = (c*a).nullspace()
            assert count == 1
            x = [int(t[0]) for t in V.tolist()]
            g = gcd(*x)
            v = fmpz_mat([[t//g] for t in x])
            w = a*v
            assert not w.is_zero() and (c*w).is_zero()
            self.chain = (v.entries(), w.entries())
            self.chain_scale = 128
        status(self.name, self.hdim, 'orbits', self.s, 'zero', self.m, 'kernel', nullity)


def parts(X):
    d = symmetry(X)
    A, B = [Part(X, d, s) for s in (1, -1)]
    P, m = X.profile()
    assert A.P*B.P == P and A.m+B.m == m
    assert not A.P % B.P
    assert (A.inc.transpose()*B.inc).is_zero()
    return A, B


def match(A, B):
    # Exact divisibility and sector uniqueness force equality of matched roots.
    pairs = {}
    U, V = [setup(Y, *Y.sector_angles())[0][:Y.s] for Y in (A, B)]
    for j, v in enumerate(V):
        i, = [i for i, u in enumerate(U) if u.overlaps(v)]
        assert i not in pairs
        pairs[i] = j
    return pairs


def finish(X, folder, A, B, bits=920):
    ctx.prec = bits
    X.sector_angles = lambda: angles(X)
    pairs = match(A, B)
    G, g = calibration(X, folder)
    p = infinity(X, angles(X)[1])
    U, V = [(acb_mat(Y.inc)*columns(Y, folder/Y.name)).transpose().tolist()
            for Y in (A, B)]
    rows = []
    for i, u in enumerate(U):
        if i not in pairs:
            rows.append(u)
            continue
        v = V[pairs[i]]
        for e in (1, -1):
            rows.append([(x+e*y)/arb(2).sqrt() for x, y in zip(u, v)])
    seed = extract(X, G, g, p, acb_mat(rows).transpose())
    # Rule out *both* parity vectors being integral by testing the plus vector
    # before dividing by sqrt(2). Use the entire ball in this exclusion.
    end = 384*cis(angles(X)[1])
    Y = acb_mat([U[i] for i in pairs]).transpose()
    Z = (Y*end-acb_mat(X.A)*Y).tolist()
    vals = acb_mat(G.inv(integer=True))*(p*g).transpose()*acb_mat([Z[j] for j in X.dual])
    for i, row in zip(pairs, vals.transpose().tolist()):
        j = next(j for j, z in enumerate(row) if
                 abs(z-real_nearest(z)) > arb('0.01') and abs(z-real_nearest(z)) < arb('0.51')
                 and z.rad() < arb('1e-10'))
        status('pure parity excluded', i, j, float(row[j].real))
    record = folder/(X.name+'.seed')
    if record.exists():
        assert json.loads(record.read_text()) == sparse(seed)
    else:
        record.write_text(json.dumps(sparse(seed)))


def real_nearest(z):
    return int((z.real.mid()+arb('0.5')).floor().unique_fmpz())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder', type=Path)
    ap.add_argument('exe', type=Path)
    ap.add_argument('bits', type=int)
    ap.add_argument('order', type=int)
    ap.add_argument('workers', type=int)
    ap.add_argument('names', nargs='+')
    ap.add_argument('--finish', action='store_true')
    args = ap.parse_args()
    for name in args.names:
        X = space(name)
        A, B = parts(X)
        if not args.finish:
            for Y in (A, B):
                path = args.folder/Y.name
                path.mkdir(exist_ok=True)
                prepare(Y, path, args.bits, args.order)
                execute(args.exe.resolve(), path, args.workers)
        finish(X, args.folder, A, B, max(920, args.bits))

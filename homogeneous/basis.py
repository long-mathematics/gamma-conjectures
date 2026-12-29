"""Integral Euler data in the projected Samokhin--van der Kallen basis."""
import json
from pathlib import Path
import sys

import numpy as np
from flint import fmpz_mat
from rootdata import Quotient, dot
from reference import exact, sparse, status


def evaluation(X):
    """Restriction matrix for the equivariant Schubert classes."""
    step = {}
    N = X.hdim
    for j, w in enumerate(X.W):
        for i in X.I:
            if w[i] > 0:
                t = X.at[X.reflect(w, i)]
                assert X.h[t] == X.h[j]+1
                step[i, j] = t
    E = []
    for w in X.W:
        parts = []
        word = X.words[w]
        for j, i in enumerate(word):
            b = dot(X.torus, X.act(word[:j], X.alpha[i]))
            assert b > 0
            parts.append((i, b))
        vals = {0: 1}
        for i, b in reversed(parts):
            for j, t in list(vals.items()):
                k = step.get((i, j))
                if k is not None:
                    vals[k] = vals.get(k, 0)-b*t
        E.append([vals.get(j, 0) for j in range(N)])
    E = fmpz_mat(E)
    assert E.is_lower_triangular()
    D, den = E.inv().numer_denom()
    assert D*E == fmpz_mat(N, N, [den if i == j else 0 for i in range(N) for j in range(N)])
    return E, D, den


def frequencies(X, w, cochars):
    p = X.character(w)
    dim = sum(p.values())
    assert dim < 2**62
    bound = max(abs(t) for x in p for t in x)
    assert max(sum(abs(int(x)) for x in v) for v in cochars)*bound < 2**62
    weights = np.array(list(p), dtype=np.int64)
    mult = np.array(list(p.values()), dtype=np.int64)
    out = []
    for v in cochars:
        vals = weights @ v
        lo, hi = int(vals.min()), int(vals.max())
        counts = np.zeros(hi-lo+1, dtype=np.int64)
        np.add.at(counts, vals-lo, mult)
        assert int(counts.sum()) == dim
        out.append({int(j)+lo: int(counts[j]) for j in np.nonzero(counts)[0]})
    return out


def table(X, folder):
    """At each fixed point evaluate every weight along twice the dual rho."""
    cochars = np.array([[dot(X.torus, X.act(X.words[w], tuple(int(i == j) for i in X.I)))
                         for j in X.I] for w in X.W], dtype=np.int64)
    tables = []
    for j, w in enumerate(X.W):
        t = frequencies(X, w, cochars)
        tables.append(t)
        status(X.name, 'character', j, sum(t[0].values()))
    (folder/(X.name+'.weights')).write_text(json.dumps(tables, separators=(',', ':')))


def read_table(X, folder):
    t = json.loads((folder/(X.name+'.weights')).read_text())
    return [[{int(k): a for k, a in cell.items()} for cell in row] for row in t]


def moments(X, D, den, t):
    """Take degree j before forgetting equivariance, multiplying ch_j by j!."""
    N = X.hdim
    exps = sorted({b for row in t for cell in row for b in cell})
    powers = fmpz_mat([[b**j for b in exps] for j in range(X.dim+1)])
    data = [[] for _ in range(X.dim+1)]
    for i in range(N):
        counts = fmpz_mat([[col[i].get(b, 0) for b in exps] for col in t])
        assert min(counts.entries()) >= 0
        for j, row in enumerate((powers*counts.transpose()).tolist()):
            data[j].append(row)
    out = []
    rows = D.tolist()
    for j, m in enumerate(data):
        part = fmpz_mat([row for i, row in enumerate(rows) if X.h[i] == j])
        a = part*fmpz_mat(m)
        q = a/den
        assert q*den == a
        out.extend(q.tolist())
    return fmpz_mat(out)


def save_basis(X, folder):
    E, D, den = evaluation(X)
    t = read_table(X, folder)
    C = moments(X, D, den, t)
    G, L, rep = exact(X, E, D, den, C)
    assert G*(L.inv(integer=True)**X.r)*((-1)**X.dim) == G.transpose()
    result = dict(euler=sparse(G), twist=sparse(L), moments=sparse(rep))
    (folder/(X.name+'.ref')).write_text(json.dumps(result, separators=(',', ':')))
    status(X.name, 'basis', X.hdim)


def space(name):
    return Quotient(name[0], int(name[1]), int(name[2:]))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    folder = Path(sys.argv[1])
    folder.mkdir(exist_ok=True, parents=True)
    for label in sys.argv[2:]:
        X = space(label)
        table(X, folder)
        save_basis(X, folder)

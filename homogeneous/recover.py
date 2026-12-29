"""Recover every marked minuscule column from rotated principal lines and covectors."""
import json
from pathlib import Path
import sys

from flint import acb, arb, ctx, fmpq_mat, fmpq_poly, fmpz_mat, fmpz_poly
from basis import space
from minuscule import eye, kernel, columns, reference_frame
from assemble import matrix
from reference import sparse
from spectrum import cis

HERE = Path(__file__).resolve().parent


def pivots(mat):
    a, rank = mat.rref()
    return [next(i for i, x in enumerate(row) if x) for row in a.tolist()[:rank]]


def stabilize(g, v):
    """Matrix of equations for X v in span(v), and the scalar function."""
    a = columns([(y*v).entries() for y in g])
    i = next(i for i, x in enumerate(v.entries()) if x)
    scalar = fmpq_mat([a.tolist()[i]])/v[i, 0]
    return (a-v*scalar).tolist(), scalar.entries()


def lift(X, G, L, B, lie, side):
    """Lift every diagonal functional through the restricted trace form."""
    n, m = X.hdim, X.r//2
    assert X.r == 2*m
    inv, linv = B.inv(), L.inv(integer=True)
    unit = fmpz_mat(n, 1, [0]*(n-1)+[1])
    assert B[0, n-1] == 1
    dual_lie = [y.transpose() for y in lie]
    all_rows = fmpq_mat([y.entries() for y in lie])
    dual_rows = fmpq_mat([y.entries() for y in dual_lie])
    eqs, weights = [], [None]*X.r
    for j in (range(m) if side == 1 else range(-m, 0)):
        v = B*((L**j if j >= 0 else linv**(-j))*unit)
        eq, weights[j % X.r] = stabilize(lie, v)
        eqs.extend(eq)
        v = ((L**(j+m)*unit).transpose()*G*inv).transpose()
        eq, weights[(j+m) % X.r] = stabilize(dual_lie, v)
        eqs.extend(eq)
    R = kernel(fmpq_mat(eqs))
    gram = R*(all_rows*dual_rows.transpose())*R.transpose()
    targets = R*columns(weights)
    indices = pivots(gram)
    assert len(indices) == X.n
    a = fmpq_mat([[gram[i, j] for j in indices] for i in range(gram.nrows())])
    t = fmpq_mat([a.tolist()[i] for i in indices]).inv()
    c = t*fmpq_mat([targets.tolist()[i] for i in indices])
    assert a*c == targets
    rows = c.transpose()*fmpq_mat([R.tolist()[i] for i in indices])*all_rows
    print(X.name, 'ray', side, 'stabilizer dimension', R.nrows(), 'trace rank', len(indices))
    return [inv*fmpq_mat(n, n, row)*B for row in rows.tolist()]


def diagonal(X, elements):
    """Find the joint diagonal characters of a triangular family."""
    n = X.hdim
    h = sum((y*(3**i) for i, y in enumerate(elements)), fmpq_mat(n, n))
    roots = sorted(t for t, d in h.charpoly().roots())
    assert len(roots) == n and len(set(roots)) == n
    lines = []
    I = fmpq_mat(eye(n))
    for t in roots:
        k = kernel(h-I*t)
        assert k.nrows() == 1
        lines.append(k.entries())
    V = columns(lines)
    inv = V.inv()
    assert inv*h*V == fmpq_mat([[int(i == j)*roots[i] for j in range(n)] for i in range(n)])
    weights = []
    for y in elements:
        p = inv*y*V
        weights.append([p[i, i] for i in range(n)])
    return V, columns(weights)


def rates(X, weights):
    """Euler exponents up to a common positive scale."""
    ctx.prec = 192
    cyclo = fmpq_poly(fmpz_poly.cyclotomic(X.r))
    keys = [fmpq_poly(row) % cyclo for row in weights.tolist()]
    z = cis(-2*arb.pi()/X.r)
    values = [sum((x*z**i for i, x in enumerate(k)), acb(0)) for k in keys]
    phase = cis(arb(13)/100)
    heights = [(u/phase).imag for u in values]
    seq = sorted(range(X.hdim), key=lambda i: -float(heights[i]))
    for i, j in zip(seq, seq[1:]):
        assert heights[i] > heights[j] or keys[i] == keys[j]
    assert all(heights[i] > 0 or heights[i] < 0 or not keys[i] for i in seq)
    assert all(not keys[i] or not keys[j] or keys[i] != keys[j]
               for i in range(X.hdim) for j in range(i))
    assert sum(not k for k in keys) == (3 if X.n == 6 else 2)
    # The two matrix orders on the rays must be opposite outside collisions.
    sector = [i for i, j in enumerate(seq) if keys[j] and
              abs((values[j]/cis(arb(11)/100)).arg()) < arb.pi()/X.r]
    assert len(sector) == (2 if X.n == 6 else 3)
    return seq, [keys[i] for i in seq], sector


def reorder(a, seq):
    rows = a.transpose().tolist()
    return columns([rows[i] for i in seq])


def reconstruct(X, G, L, moments):
    B, lie = reference_frame(X, moments)
    v, alpha = diagonal(X, lift(X, G, L, B, lie, 1))
    w, beta = diagonal(X, lift(X, G, L, B, lie, -1))
    assert alpha == beta
    order, keys, sector = rates(X, alpha)
    P, M = reorder(v, order), reorder(w, order)
    q = P.inv()*M
    n = X.hdim
    # Upper column operations on M preserve prefixes. Make q lower triangular.
    for i in range(n):
        assert q[i, i]
        for j in range(i+1, n):
            a = q[i, j]/q[i, i]
            if a:
                for k in range(n):
                    q[k, j] -= a*q[k, i]
                    M[k, j] -= a*M[k, i]
    assert P*q == M and all(not q[i, j] for j in range(n) for i in range(j))
    C = M.transpose()*G*M
    for i in range(n):
        for j in range(i):
            assert not C[i, j]
            if keys[i] == keys[j]:
                assert not C[j, i]
    cols = []
    for i, x in enumerate(M.transpose().tolist()):
        a = C[i, i].sqrt()
        assert a and a*a == C[i, i]
        if next(t for t in x if t) < 0:
            a = -a
        assert all((t/a).q == 1 for t in x)
        cols.append([int(t/a) for t in x])
    Z = fmpz_mat(cols).transpose()
    assert abs(Z.det()) == 1
    print(X.name, 'marked columns', n, 'zero positions', [j+1 for j, key in enumerate(keys) if not key])
    return Z, sector


def compare(X, folder=None):
    data = json.loads((HERE/(X.name+'.json')).read_text())
    if folder is not None:
        raw = json.loads((folder/(X.name+'.ref')).read_text())
        assert all(data[k] == raw[k] for k in ('euler', 'twist', 'moments'))
    G, L, C = [matrix(X.hdim, data[k]) for k in ('euler', 'twist', 'moments')]
    assert [C[i, X.hdim-1] for i in range(X.hdim)] == [1]+[0]*(X.hdim-1)
    Z, positions = reconstruct(X, G, L, C)
    assert sparse(Z) == data['columns']
    seed = [sparse(Z)[i] for i in positions]
    if folder is not None:
        assert seed == json.loads((folder/(X.name+'.seed')).read_text())
    print(X.name, 'sector', seed)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    for name in ['E61', 'E66', 'E77']:
        compare(space(name), root)

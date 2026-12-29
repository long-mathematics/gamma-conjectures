"""Test the proposed basis in its own coordinates, without diagonalization or lifting."""
import json
from pathlib import Path

from flint import acb, arb, ctx, fmpq_mat, fmpq_poly, fmpz_mat, fmpz_poly

from basis import space
from minuscule import reference_frame
from assemble import matrix

HERE = Path(__file__).resolve().parent


def nullspace(a):
    """Eliminate over Q and make one row for each free coordinate."""
    mat, rank = a.rref()
    rows = mat.tolist()[:rank]
    n = a.ncols()
    piv = [next(i for i, v in enumerate(row) if v) for row in rows]
    sol = []
    for j in reversed(range(n)):
        if j in piv:
            continue
        v = [int(i == j) for i in range(n)]
        for i, r in zip(piv, rows):
            v[i] = -r[j]
        sol.append(v)
    b = fmpq_mat(sol)
    assert b.rank() == n-rank and not any((b*a.transpose()).entries())
    return b


def weights(X, L, G, Z, lie, side):
    """Verify all stabilizer elements at once in the submitted columns."""
    n, r = X.hdim, X.r
    m = r//2
    t = Z.inv(integer=True)
    unit = fmpz_mat(n, 1, [0]*(n-1)+[1])
    p = L.inv(integer=True)
    vectors = [t*((L**i if i >= 0 else p**(-i))*unit) for i in range(-m, m)]
    covectors = [(L**i*unit).transpose()*G*Z for i in range(r)]
    constraints = []
    scalars = [None]*r
    for j in (range(m) if side == 1 else range(-m, 0)):
        for col in [False, True]:
            v = vectors[j+m] if col else covectors[j+m]
            y = [(b*v if col else v*b).entries() for b in lie]
            arr = list(zip(*y))
            k = max(i for i, x in enumerate(v.entries()) if x)
            val = [x/v.entries()[k] for x in arr[k]]
            scalars[(j if col else j+m) % r] = val
            for a, row in zip(v.entries(), arr):
                constraints.append([x-a*z for x, z in zip(row, val)])
    U = nullspace(fmpq_mat(constraints))
    assert U.nrows() == (19 if X.n == 6 else 33)
    base = U*fmpq_mat([b.entries() for b in lie])
    diag = fmpq_mat([[u[i*n+i] for i in range(n)] for u in base.tolist()])
    assert diag.rank() == X.n
    for row in base.tolist():
        assert all(not row[i*n+j] for i in range(n) for j in range(n) if side*(i-j) < 0)
    # The diagonal space has nondegenerate Euclidean dot product over Q.
    # In it, find the representing vectors for the row/column functionals.
    R, rank = diag.rref()
    D = fmpq_mat(R.tolist()[:rank])
    forms = U*fmpq_mat(scalars).transpose()
    T = diag*D.transpose()
    W = D.transpose()*(T.transpose()*T).inv()*T.transpose()*forms
    assert diag*W == forms
    return W, base


def test_spectrum(X, W, bases):
    n, r = X.hdim, X.r
    ctx.prec = 256
    mod = fmpq_poly(fmpz_poly.cyclotomic(r))
    keys = [fmpq_poly(row) % mod for row in W.tolist()]
    root = acb(0, -2*arb.pi()/r).exp()
    phase = acb(0, -arb(13)/100).exp()
    def value(p):
        v = acb(0)
        for x in reversed(list(p)):
            v = v*root+x
        return v
    heights = [(phase*value(t)).imag for t in keys]
    a = [sum(x*3**i for i, x in enumerate(row)) for row in W.tolist()]
    b = [sum(x*(-5)**i for i, x in enumerate(row)) for row in W.tolist()]
    assert len(set(a)) == len(set(b)) == n
    for i, (k, h) in enumerate(zip(keys, heights)):
        for j in range(i):
            if keys[j] != k:
                assert heights[j] > h
            else:
                assert not k and a[j] < a[i]
                for M in bases:
                    assert all(not row[i*n+j] and not row[j*n+i] for row in M.tolist())
    # Compare the entire multiset of values by its characteristic polynomial.
    coeff = [fmpq_poly([1])]
    for k in keys:
        coeff = [fmpq_poly()] + coeff
        for i in range(len(coeff)-1):
            coeff[i] = (coeff[i]-k*coeff[i+1]) % mod
    real = X.A.charpoly()
    assert real[n-r] != 0
    scale = coeff[n-r] / real[n-r]
    assert value(scale).real > 0
    conjugate = fmpq_poly([0]*(r-1)+[1])
    assert scale(conjugate) % mod == scale
    for i, v in enumerate(coeff):
        assert v == real[i]*scale**((n-i)//r) % mod
        assert not real[i] or (n-i) % r == 0
    print(X.name, 'all stabilizers triangular, two separators, spectrum scale^r', scale)


def check(name):
    X = space(name)
    d = json.loads((HERE/(X.name+'.json')).read_text())
    G, L, C, Z = [matrix(X.hdim, d[k]) for k in ('euler', 'twist', 'moments', 'columns')]
    B, g = reference_frame(X, C)
    U = B*Z
    inv = U.inv()
    lie = [inv*x*U for x in reversed(g)]
    a, p = weights(X, L, G, Z, lie, 1)
    b, q = weights(X, L, G, Z, lie, -1)
    assert a == b
    test_spectrum(X, a, [p, q])
    return X, C*Z, a


def cross(left, right):
    X, A, x = left
    Y, B, y = right
    switch = (5, 1, 4, 3, 2, 0)
    perm = [Y.at[tuple(v[i] for i in switch)] for v in X.W]
    assert all(X.A[i, j] == Y.A[u, v] for i, u in enumerate(perm) for j, v in enumerate(perm))
    assert x == y
    chosen = fmpz_mat([B.tolist()[j] for j in perm])
    for c, d in zip(A.transpose().tolist(), chosen.transpose().tolist()):
        assert c == d or c == [-v for v in d]
    print('Cayley plane diagram involution agrees at every position up to sign')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    cross(check('E61'), check('E66'))
    check('E77')

"""Rational Lie algebra and cohomology checks on the exceptional minuscule spaces."""
from functools import reduce
from math import factorial, gcd

from flint import fmpq_mat, fmpz_mat, fmpq

from basis import evaluation


def eye(n):
    return fmpz_mat(n, n, [int(i == j) for i in range(n) for j in range(n)])


def columns(a):
    return fmpq_mat(a).transpose()


def kernel(a):
    """Rows span the right kernel over Q. Only the span will be used."""
    rows = []
    for r in a.tolist():
        v = [int(x) for x in fmpq_mat([r]).numer_denom()[0].entries()]
        g = reduce(gcd, v, 0)
        if g:
            rows.append([x//g for x in v])
    if not rows:
        return fmpq_mat(eye(a.ncols()))
    mat = fmpz_mat(rows)
    basis, n = mat.nullspace()
    assert mat.rank() + n == mat.ncols()
    out = []
    for j in range(n):
        v = [int(basis[i, j]) for i in range(basis.nrows())]
        g = reduce(gcd, v)
        out.append([x//g for x in v])
    H = fmpq_mat(out) if out else fmpq_mat(0, mat.ncols())
    assert H.rank() == n and (n == 0 or not any((a*H.transpose()).entries()))
    return H


def homogeneous(X, a, degree):
    return fmpz_mat([[v if hi-hj == degree else 0 for v, hj in zip(row, X.h)]
                     for hi, row in zip(X.h, a.tolist())])


def generators(X):
    """Downward arrows in weight, upward arrows in Schubert degree."""
    assert X.name in ('E6P1', 'E6P6', 'E7P7')
    N = X.hdim
    h, simple = [], {}
    for i in X.I:
        diag = fmpz_mat(N, N)
        e = fmpz_mat(N, N)
        for j, w in enumerate(X.W):
            assert abs(w[i]) <= 1
            diag[j, j] = w[i]
            if w[i] == 1:
                e[X.at[X.reflect(w, i)], j] = 1
        assert e.transpose()*e - e*e.transpose() == diag
        h.append(diag)
        simple[tuple(int(i == j) for j in X.I)] = e
    assert sum(simple.values(), fmpz_mat(N, N)) == X.H
    positive = simple.copy()
    while True:
        old = len(positive)
        for p, a in list(positive.items()):
            for q, b in simple.items():
                c = a*b-b*a
                if c.is_zero():
                    continue
                r = tuple(i+j for i, j in zip(p, q))
                if r in positive:
                    assert positive[r] in (c, -c)
                else:
                    positive[r] = c
        if old == len(positive):
            break
    assert set(positive) == {p for p, q in X.roots}
    theta = max(positive, key=sum)
    assert sum(theta) == X.r-1
    quantum = X.A/X.r - X.H
    assert quantum in (positive[theta].transpose(), -positive[theta].transpose())
    assert quantum == homogeneous(X, quantum, 1-X.r)
    # Normality with the diagonal metric of the note.
    assert quantum*quantum.transpose()-quantum.transpose()*quantum == sum(
        (i*y for i, y in zip(theta, h)), fmpz_mat(N, N))
    for i, e in enumerate(simple.values()):
        assert e*quantum.transpose() == quantum.transpose()*e
        for j, f in enumerate(simple.values()):
            if i != j:
                assert e*f.transpose() == f.transpose()*e
    pos = list(positive.values())
    matrices = h + pos + [u.transpose() for u in pos]
    degrees = [0]*X.n + list(map(sum, positive)) + [-sum(p) for p in positive]
    assert all(homogeneous(X, a, k) == a for k, a in zip(degrees, matrices))
    return matrices, degrees, list(simple.values())


def membership(X, matrices, degrees, simple):
    """Check closure under the Lie generators by exact coordinates."""
    N = X.hdim
    D = {}
    for m, d in zip(matrices, degrees):
        D.setdefault(d, []).append(m)
    assert len(matrices) == (78 if X.n == 6 else 133)
    assert fmpz_mat([x.entries() for x in matrices]).rank() == len(matrices)
    # Verify the Serre relations and Cartan brackets. The simple matrices
    # and their transposes generate a quotient of the simple Lie algebra.
    for i, e in enumerate(simple):
        for j, f in enumerate(simple):
            assert matrices[i]*f-f*matrices[i] == -X.C[i][j]*f
            if i == j:
                continue
            y = f
            for k in range(1-X.C[i][j]):
                y = e*y-y*e
            assert y.is_zero()
    grading = fmpz_mat([[int(i == j)*(2*X.h[i]-X.dim) for j in range(N)] for i in range(N)])
    assert fmpz_mat([u.entries() for u in D[0]+[grading]]).rank() == X.n
    return D


def cup(X, E, D, den, a, j):
    """Multiply by a homogeneous class using its equivariant lift."""
    y = E*a
    M = D*fmpz_mat([[y[i, 0]*b for b in row] for i, row in enumerate(E.tolist())])
    return homogeneous(X, M, j)/den


def centralizer(X, mats, grades, E, D, den):
    """Joint eigenlines, including the repeated Euler value."""
    n = X.hdim
    degrees = []
    z = []
    for d in range(X.r):
        block = [a for a, j in zip(mats, grades) if j % X.r == d]
        ad = columns([(a*X.A-X.A*a).entries() for a in block])
        ker = kernel(ad)
        assert ker.nrows() <= 1
        if ker.nrows() == 0:
            continue
        assert d
        v = sum((j*a for j, a in zip(map(int, ker.entries()), block)), fmpz_mat(n, n))
        assert X.A*v == v*X.A
        a = homogeneous(X, v, d)
        assert v == a + homogeneous(X, v, d-X.r)
        c = fmpz_mat(n, 1, [a[i, 0] for i in range(n)])
        assert not c.is_zero() and cup(X, E, D, den, c, d) == a
        assert all(v*x == x*v for x in z)
        z.append(v)
        degrees.append(d)
    assert degrees == ([1, 4, 5, 7, 8, 11] if X.n == 6 else [1, 5, 7, 9, 11, 13, 17])
    # One element separates all weights, with no choice of numerical roots.
    y = sum((2**i*a for i, a in enumerate(z)), fmpz_mat(n, n))
    p = y.charpoly()
    assert p.gcd(p.derivative()).degree() == 0
    return degrees


def gamma(X, E, D, den, blocks):
    """Remove the odd zeta values by a Lie algebra normalization."""
    n = X.hdim
    p = fmpq_mat(n, n)
    values = [X.tangent(w) for w in X.W]
    for j in range(1, X.dim+1):
        M = D*fmpz_mat([[t*sum(b**j for b in w) for t in row]
                       for w, row in zip(values, E.tolist())])
        a = homogeneous(X, M, j)/den
        if j % 2:
            if not a.is_zero():
                b = blocks.get(j, [])
                assert fmpz_mat([v.entries() for v in b+[a]]).rank() == len(b)
        else:
            p -= fmpq_mat(a)*(fmpq.bernoulli(j)/(2*j*factorial(j)))
    y = t = fmpq_mat(eye(n))
    for k in range(1, X.dim//2+1):
        t = p*t/k
        y += t
    assert not any((p*t).entries())
    return y


def reference_frame(X, moments):
    E, D, den = evaluation(X)
    mats, grades, simple = generators(X)
    blocks = membership(X, mats, grades, simple)
    degrees = centralizer(X, mats, grades, E, D, den)
    even = gamma(X, E, D, den, blocks)
    c = fmpq_mat([[fmpq(v, factorial(h)) for v in row]
                  for h, row in zip(X.h, moments.tolist())])
    print(X.name, 'Lie dimension', len(mats), 'centralizer degrees', degrees)
    return even*c, mats

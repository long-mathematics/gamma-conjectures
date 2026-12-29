"""Compare the Wronskian prediction with independently transported sector columns."""
from collections import Counter
from functools import cache
from math import prod
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from flint import arb, ctx, fmpz_mat

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'homogeneous'))
from basis import evaluation, moments, space
from rootdata import dot
from seeds import restore, matrix, angles
from spectrum import cis, base_roots
from replay import unitriangular


def untwisted(X, C):
    """Chern moments of E_{0,d} by fixed-point weights, in the reference."""
    n = X.n
    E, D, denominator = evaluation(X)
    weights = []
    for w in X.W:
        def fundamental(i):
            e = tuple(int(j == i) for j in X.I)
            return dot(X.torus, X.act(X.words[w], e))
        a = list(map(fundamental, X.I))
        a[-1] *= 2
        eps = [b-c for b, c in zip(a, [0]+a)]
        assert all(c % 2 == 0 for c in eps)
        weights.append(eps)
    t = [[Counter((-x-y+dot(z, signs))//2 for signs in product((-1, 1), repeat=n-2))
          for x, y, *z in weights]]
    for d in range(1, n):
        t.append([Counter(j*x+(d-1-j)*y for j in range(d)) for x, y, *_ in weights])
    raw = moments(X, D, denominator, t)
    R = C.solve(raw)
    assert all(x.q == 1 for x in R.entries())
    M = fmpz_mat([[int(x) for x in row] for row in R.tolist()])
    assert C*M == raw
    return M


def rectangle(X):
    """Euler form on Kuznetsov's blocks by the signed Weyl dimension polynomial."""
    n = X.n
    rho = tuple(2*n-2*i-1 for i in range(n))

    def alternating(a):
        return prod(a)*prod((v*v-w*w) for i, v in enumerate(a) for w in a[i+1:])

    denominator = alternating(rho)

    @cache
    def euler(d, e, a):
        if d and e:
            weights = [(2*(e-1-j), 2*(j-d+1)) + (0,)*(n-2) for j in range(min(d, e))]
        elif e:
            weights = [(2*e-1, 1) + (1,)*(n-2)]
        elif d:
            weights = [(-1, 1-2*d) + (1,)*(n-2)]
        else:
            weights = [(0, 0) + (2,)*j + (0,)*(n-2-j) for j in range(n-1)]
        answer = 0
        for wt in weights:
            b = [x+y+(2*a if i < 2 else 0) for i, (x, y) in enumerate(zip(rho, wt))]
            value, rem = divmod(alternating(b), denominator)
            assert rem == 0
            answer += value
        return answer

    rows = [(q+int(not d), d) for q in range(X.r) for d in [*range(1, n), 0]]
    def form(delta):
        return fmpz_mat([[euler(d, e, k2-k+delta) for k2, e in rows] for k, d in rows])
    G = form(0)
    unitriangular(G)
    L = G.inv(integer=True)*form(1)
    assert L.transpose()*G*L == G
    assert -G*(L.inv(integer=True)**X.r) == G.transpose()
    E0 = fmpz_mat([[int(i == j) for j in [n-1, *range(n-1)]] for i in range(X.hdim)])
    v = L.inv(integer=True)*fmpz_mat(X.hdim, 1, [int(i == n-1) for i in range(X.hdim)])
    for i in range(X.hdim):
        E0[i, 0] = v[i, 0]
    return G, L, E0, rows


def measured(X, folder):
    """Re-express the transported columns in the fixed rectangular lattice."""
    G, L, E0, labels = rectangle(X)
    H, T, C = restore(X, folder)
    U = untwisted(X, C)
    cols = []
    for j in range(X.r):
        rows = U.transpose().tolist()
        cols.extend(rows[1:]+[(T*fmpz_mat(X.hdim, 1, rows[0])).entries()])
        U = T*U
    M = fmpz_mat(cols).transpose()
    assert M.transpose()*H*M == G and T*M == M*L
    assert M*E0 == untwisted(X, C)
    V = matrix(X.hdim, json.loads((folder/(X.name+'.seed')).read_text()))
    return M.inv(integer=True)*V


def labels(X):
    n, r, N = X.n, X.r, 2*X.n-1
    assert N == r+1
    pi = arb.pi()
    theta = arb(1)/(2*r)
    phi = -pi/2-theta
    assert 0 < theta < pi/(2*r) and 0 < angles()[1]-phi < pi
    poles = {}
    for m in range(3-n, 3-n+2*r):
        for d in range(m % 2, n, 2):
            k = (m-d)//2
            R = arb(1) if not d else 2*(pi*d/N).cos()
            poles[k, d] = r*(4*R**N).root(r)*cis(pi*(1-m)/r)
    assert len(poles) == X.hdim

    def order(phase):
        h = {label: (z/cis(phase)).imag for label, z in poles.items()}
        rows = sorted(poles, key=lambda a: -float(h[a]))
        assert all(h[a] > h[b] for a, b in pairwise(rows))
        return rows

    first = order(phi)
    for i, (k, d) in enumerate(first):
        assert (2*i < X.hdim) == (2*k+d <= n)
    return first, order(angles()[1]), poles


def reorder(G, columns, sequence, target, right=False, keep=False):
    """Move the desired next entry into position, keeping it fixed for the initial flag sorts."""
    seq = list(sequence)
    c = list(columns)
    out = []
    steps = 0
    for label in target[::-1] if right else target:
        j = seq.index(label)
        seq.pop(j)
        v = c.pop(j)
        for t in (range(j, len(c)) if right else reversed(range(j))):
            w = c[t]
            pair = (w.transpose()*G*v if not right else v.transpose()*G*w)[0, 0]
            if keep:
                c[t] = w-pair*v
            else:
                v -= pair*w
            steps += 1
        out.append(v)
    assert not c and not seq
    return (out[::-1] if right else out), steps


def check(n, folder, records):
    X = space('B'+str(n)+'2')
    G, L, E0, _ = rectangle(X)
    first, last, poles = labels(X)
    Linv = L.inv(integer=True)
    twists = {k: ((L**k) if k >= 0 else (Linv**(-k)))*E0 for k, d in set(first)}
    def vec(label):
        k, d = label
        return fmpz_mat(X.hdim, 1, [twists[k][i, d] for i in range(X.hdim)])
    def check_list(c):
        M = fmpz_mat([v.entries() for v in c]).transpose()
        unitriangular(M.transpose()*G*M)
        assert abs(M.det()) == 1
    # Stable sort by the sum, breaking ties in the rectangle order.
    def key(a):
        k, d = a
        return 2*k+d, k-int(d == 0), d or n
    init = sorted(first, key=key)
    cols = list(map(vec, init))
    check_list(cols)
    h = X.hdim//2
    P, left = reorder(G, cols[:h], init[:h], first[:h], keep=True)
    S, right = reorder(G, cols[h:], init[h:], first[h:], True, keep=True)
    check_list(P+S)
    final, moves = reorder(G, P+S, first, last)
    check_list(final)
    base, m = base_roots(X, angles()[0])
    assert not m and len(base) == n
    selected = [i for i, a in enumerate(last)
                if abs((poles[a]/cis(angles()[0])).arg()) < arb.pi()/X.r]
    assert len(selected) == n
    matched = []
    for i in selected:
        j, = [j for j, z in enumerate(base) if z.overlaps(poles[last[i]])]
        matched.append(j)
    assert sorted(matched) == list(range(n))
    V = matrix(X.hdim, records[X.name])
    if folder:
        assert V == measured(X, folder)
    for j, i in enumerate(selected):
        v = fmpz_mat(X.hdim, 1, [V[t, j] for t in range(X.hdim)])
        assert v == final[i] or v == -final[i], (X.name, j, i, last[i])
    print(X.name, 'columns', X.hdim, 'first moves', left+right, 'rotation', moves,
          'matched transported columns', n, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ctx.prec = 640
    records = json.loads(Path(__file__).with_name('sectors.json').read_text())
    folder = Path(sys.argv[1]) if len(sys.argv)>1 else None
    for n in range(3, 10):
        check(n, folder, records)

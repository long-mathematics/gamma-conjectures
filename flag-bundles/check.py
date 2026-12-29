"""Independent exact first-order test for a two-node flag over a maximal quotient."""
from collections import deque
from math import comb
from pathlib import Path
import sys

from flint import fmpz_mat, fmpz_poly
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "homogeneous"))
from rootdata import Quotient, dot, sub


def intersects_perron(C, g):
    """Certify that the complementary factor is nonzero at the Perron root."""
    h, rem = divmod(C.charpoly(), g)
    assert not rem and h.leading_coefficient() > 0
    m = C.nrows()
    v = fmpz_mat([[1]]*m)
    for _ in range(1000):
        u = C*v
        if _ % 5 == 0:
            # Round a Collatz lower bound down to a dyadic rational.
            b = 2**20
            a = min(int(b*u[i, 0]//v[i, 0]) for i in range(m))
            # b^deg h((a+x)/b) has positive coefficients.
            if all(sum(h[j]*b**(h.degree()-j)*comb(j,k)*a**(j-k)
                       for j in range(k,h.degree()+1)) > 0
                   for k in range(h.degree()+1)):
                return
        v = u+v
    raise ArithmeticError("Did not exclude a positive zero of the complement.")


def verify(kind, n, j, k):
    Y = Quotient(kind, n, j)
    j -= 1
    k -= 1
    e = tuple(int(i == k) for i in Y.I)
    words = {e: ()}
    q = deque([e])
    while q:
        x = q.popleft()
        for i in Y.I:
            if i != j and x[i] > 0:
                z = Y.reflect(x, i)
                if z not in words:
                    words[z] = (i,)+words[x]
                    q.append(z)

    m = len(words)
    p = sub(Y.omega, -1, e)
    reps = {}
    heights = []
    for a, v in enumerate(Y.W):
        for b, w in enumerate(words.values()):
            r = Y.words[v]+w
            z = Y.act(r, p)
            assert z not in reps
            reps[z] = (a, b, len(r), r)
            if a == 0:
                heights.append(len(r))

    tangent = [(tuple(dot(c, x) for c in Y.C), y[j], y[k])
               for x,y in Y.roots if x[j]+x[k]]
    r, s = [sum(x[i] for x,d,f in tangent) for i in (j,k)]
    assert r < Y.r and max(b[2] for b in reps.values()) == len(tangent)
    # Cache each reflection on roots so that E8 needs only table lookups.
    roots = [tuple(dot(c,x) for c in Y.C) for x,y in Y.roots]
    roots += [tuple(-t for t in x) for x in roots]
    position = {x:i for i,x in enumerate(roots)}
    reflections = [[position[Y.reflect(x,i)] for x in roots] for i in Y.I]

    def action(word):
        perm = list(range(len(roots)))
        for i in word:
            perm = [perm[h] for h in reflections[i]]
        return perm

    base = [action(Y.words[v]) for v in Y.W]
    fiber = [action(w) for w in words.values()]
    tangent = [(position[x],d,f) for x,d,f in tangent]
    B = [{}, {}]
    seen = set()
    for v, (a,b,h,w) in reps.items():
        for x,d,f in tangent:
            t = sub(v, d+f, roots[base[a][fiber[b][x]]])
            u,l,L,_ = reps[t]
            c = d*r+f*s
            if L != h+1 and L != h+1-c:
                continue
            if L == h+1:
                d=f=0
            D = Y.r*d+Y.h[u]-Y.h[a]
            assert D >= 0
            # With q_v=t^s, q_h=Q eps^rY t^(r-rY) the t power
            # after conjugation by fiber degree is exactly 1-D.
            assert f*s+(r-Y.r)*d+heights[l]-heights[b] == 1-D
            if D > 1:
                continue
            if D == 0:
                assert u == a and d == 0
            else:
                seen.add(d)
            key = (u,a)
            if key not in B[D]:
                B[D][key] = fmpz_mat(m,m)
            B[D][key][l,b] += c

    C = B[0][0,0]
    assert len(B[0]) == Y.hdim and all(R == C for R in B[0].values())
    # The Perron root is simple by irreducibility.
    I = fmpz_mat([[int(i==j) for i in range(m)] for j in range(m)])
    P = (C + I)**(m-1)
    assert min(P.entries()) > 0
    poly = C.charpoly()
    g = poly
    N = Y.hdim
    pairs = {(u,a) for u in range(N) for a in range(N) if Y.A[u,a]}
    assert set(B[1]) == pairs
    # adj(z-C) by the coefficient recursion in (z-C) adj(z-C)=chi(z)I.
    A = I
    adj = []
    for i in reversed(range(m)):
        adj.insert(0, A)
        A = C*A + I*poly[i]
    assert A == fmpz_mat(m,m)
    tests = set()
    for (u,a), R in B[1].items():
        D = R-I*Y.A[u,a]
        entries = tuple((i,j,D[i,j]) for i in range(m)
                        for j in range(m) if D[i,j])
        if entries in tests:
            continue
        tests.add(entries)
        test = fmpz_poly([sum(B[j,i]*c for i,j,c in entries) for B in adj])
        g = g.gcd(test)
    assert g.degree() > 0 and poly.gcd(poly.derivative()).degree() < m
    intersects_perron(C,g)
    print(Y.name, "extra", k+1, "sizes", N, m, "degrees", *sorted(seen),
          "blocks", len(B[1]), "differences", len(tests), "gcd", g.degree())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for kind,n in (("G",2), ("B",4), ("C",4), ("D",4), ("F",4)):
        for j in range(1,n+1):
            for k in range(1,n+1):
                if j != k:
                    verify(kind,n,j,k)
    for kind,n,j,k in (("D",6,1,3), ("C",6,1,6), ("B",6,1,6),
                        ("E",6,1,2), ("E",6,6,3), ("E",7,7,1),
                        ("E",7,7,6), ("E",8,8,7)):
        verify(kind,n,j,k)

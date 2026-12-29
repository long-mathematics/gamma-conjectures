"""Picard-one quantum Chevalley matrices and characters from a Cartan matrix."""
from collections import Counter
from pathlib import Path
import sys

from flint import fmpz_mat
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'rank-seven'))
from geometry import Space


def cartan(kind, n):
    """Columns are simple roots in fundamental weight coordinates."""
    a = [[2*(i == j)-int(abs(i-j) == 1) for j in range(n)] for i in range(n)]
    if kind == 'E':
        assert 6 <= n <= 8
        a[1][0] = a[0][1] = 0
        a[1][2] = a[2][1] = 0
        a[0][2] = a[2][0] = -1
        a[1][3] = a[3][1] = -1
    elif kind == 'D':
        assert n >= 4
        a[-1][-2] = a[-2][-1] = 0
        a[-1][-3] = a[-3][-1] = -1
    elif kind == 'F':
        assert n == 4
        a[2][1] = -2
    elif kind == 'G':
        assert n == 2
        a[0][1] = -3
    elif kind == 'B':
        a[-1][-2] = -2
    elif kind == 'C':
        a[-2][-1] = -2
    else:
        assert kind == 'A'
    return tuple(tuple(r) for r in a)


def sub(x, t, y):
    return tuple(a-t*b for a, b in zip(x, y))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def positive(C):
    """Pairs of root and coroot, both in their simple bases."""
    n = len(C)
    rows = range(n)
    D = tuple(zip(*C))
    todo = []
    for i in rows:
        u = tuple(int(i == j) for j in rows)
        todo.append((u, u))
    pairs = set(todo)
    while todo:
        x, y = todo.pop()
        for i in rows:
            a = list(x)
            b = list(y)
            a[i] -= dot(C[i], x)
            b[i] -= dot(D[i], y)
            pair = tuple(a), tuple(b)
            if pair not in pairs:
                pairs.add(pair)
                todo.append(pair)
    roots = sorted((x, y) for x, y in pairs if min(x) >= 0)
    assert 2*len(roots) == len(pairs)
    assert all(min(y) >= 0 and dot([dot(c, x) for c in C], y) == 2 for x, y in roots)
    return roots


class Quotient:
    profile = Space.profile

    def __init__(self, kind, n, k):
        assert 1 <= k <= n
        self.kind, self.n, self.k = kind, n, k
        self.name = kind+str(n)+'P'+str(k)
        self.C = C = cartan(kind, n)
        self.alpha = tuple(zip(*C))
        self.I = I = range(n)
        self.omega = omega = tuple(int(i == k-1) for i in I)
        self.roots = roots = positive(C)
        self.torus = torus = tuple(sum(y[i] for x, y in roots) for i in I)
        assert all(dot(x, torus) == 2 for x in self.alpha)
        self.tan = tan = [(tuple(dot(c, x) for c in C), y[k-1])
                          for x, y in roots if x[k-1]]
        self.dim = F = len(tan)
        c1 = tuple(sum(x[i] for x, j in tan) for i in I)
        self.r = r = c1[k-1]
        assert r > 0 and c1 == tuple(r*a for a in omega)
        # Minimal representatives indexed by the orbit of omega_k.
        self.words = words = {omega: ()}
        layer = [omega]
        for d in range(1, F+1):
            next_layer = set()
            for w in layer:
                for i in I:
                    if w[i] <= 0:
                        continue
                    v = self.reflect(w, i)
                    word = (i,) + words[w]
                    if v in words:
                        assert len(words[v]) == d
                        word = min(words[v], word)
                    words[v] = word
                    next_layer.add(v)
            layer = next_layer
        assert len(layer) == 1
        self.W = W = sorted(words, key=lambda w: (len(words[w]), words[w]))
        self.hdim = N = len(W)
        self.at = pos = {w: i for i, w in enumerate(W)}
        self.h = h = [len(words[w]) for w in W]
        assert h[0] == 0 and h[-1] == F
        assert all(self.act(words[w], omega) == w for w in W)
        self.blocks = blocks = [[i for i, j in enumerate(h) if j % r == d] for d in range(r)]
        # Apply the longest element on the left.
        x = (1,)*n
        q = []
        while max(x) > 0:
            i = next(i for i in I if x[i] > 0)
            q.append(i)
            x = self.reflect(x, i)
        assert x == (-1,)*n and len(q) == len(roots)
        self.longest = tuple(q)
        self.dual = dual = [pos[self.act(q, w)] for w in W]
        self.A = A = fmpz_mat(N, N)
        self.H = H = fmpz_mat(N, N)
        for j, w in enumerate(W):
            for x, d in tan:
                v = sub(w, d, self.act(words[w], x))
                i = pos[v]
                if h[i] == h[j]+1:
                    H[i, j] += d
                if h[i]-h[j] in (1, 1-r*d):
                    A[i, j] += r*d
        for i, j in enumerate(dual):
            assert dual[j] == i and h[j] + h[i] == F
            for l in range(N):
                assert A[j, l] == A[dual[l], i] and H[j, l] == H[dual[l], i]
        self.Ar = [fmpz_mat([[A[i, j] for j in b] for i in blocks[(p+1) % r]])
                   for p, b in enumerate(blocks)]

    def reflect(self, w, i):
        return sub(w, w[i], self.alpha[i])

    def act(self, word, x):
        for i in reversed(word):
            x = self.reflect(x, i)
        return x

    def tangent(self, w):
        vals = [dot(self.torus, self.act(self.words[w], a)) for a, d in self.tan]
        assert len(vals) == self.dim and all(vals)
        assert sum(vals) == self.r*dot(self.torus, w)
        return vals

    def cost(self, w):
        """A shortest word for moving the negative Steinberg weight into the chamber."""
        lam = tuple(int(t < 0) for t in w)
        neg = self.act(self.words[w][::-1], tuple(-x for x in lam))
        word = []
        while min(neg) < 0:
            i = next(i for i in self.I if neg[i] < 0)
            word.append(i)
            neg = self.reflect(neg, i)
        assert neg == self.act(self.longest, tuple(-x for x in lam))
        return neg, word

    def character(self, w, limit=None):
        highest, word = self.cost(w)
        p = Counter({highest: 1})
        for i in reversed(word):
            h = Counter()
            a = self.alpha[i]
            for b, count in p.items():
                m = b[i]
                for l in range(min(m+1, 0), max(m+1, 0)):
                    h[sub(b, l, a)] += count if m >= 0 else -count
            assert min(h.values()) >= 0
            p = +h
            if limit and len(p) > limit:
                raise OverflowError((len(p), w))
        for i in self.I:
            if i != self.k-1:
                assert all(p[self.reflect(x, i)] == c for x, c in p.items())
        return {tuple(-t for t in x): c for x, c in p.items()}

    def report(self):
        P, m = self.profile(True)
        print(self.name, self.dim, self.r, self.hdim, P.degree(), m,
              self.hdim-sum(a.rank() for a in self.Ar), P.gcd(P.derivative()).degree(),
              max(len(self.cost(w)[1]) for w in self.W), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    for name in sys.argv[1:]:
        Quotient(name[0], int(name[1]), int(name[2:])).report()

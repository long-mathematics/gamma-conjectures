"""All-rank triangularity proof for symplectic two-step flags.

Run without -O. No packages required. See the matching section of main.tex.
The combinatorial inverse, the two character calculations and the
orthant subdivision below are the entire computational part of the proof.
"""

from functools import cache
from collections import Counter
from itertools import product


def forms(n, m, H, i):
    # return rows at index i, H=floor(m/2), t=max(0,m-n)
    t = max(0, m - n)
    A = lambda j: (j, m - j)
    D = lambda j: (-j, j - m)
    R = lambda j: (j, j - m)
    S = lambda j: (j - m, j)
    if i == t:
        if m < n:
            yield (m + 1, 1), [A(m)], [A(0)]
            if m < n - 1:
                yield (m + 1, m + 2), [A(0)], []
            yield (m + 1, -m), [R(H)], ([A(0)] if m == n - 1 else [])
            yield (-m, m + 1), [S(H)], [R(H)]
            if m >= 2:
                yield (-m, 1 - m), [D(1)], [R(0)]
        elif m <= 2 * n - 2:
            yield (-n, t + 1), [A(n), S(t + 1)], []
            if t == 0:
                if m == 2 * H:
                    yield (-m, 1 - m), [S(H)], []
                else:
                    yield (-m, 1 - m), [S(H), R(H + 1)], [R(H)]
            else:
                yield (-n, -t), [R(n)], [R(n - 1)]
                yield (-t, -n), [S(n - 1), R(n)], [R(n - 1)]
        else:
            yield (-t, -n), [A(n)], []
        return
    if m + 2 - i <= n:
        yield (i, m + 2 - i), [A(m - i)], [A(i - 1)]
    else:
        yield (i, -n), [A(m - i)], []
    if 2 * i < m:
        yield (m + 1 - i, i + 1), [A(i)], [A(m - i)]
        yield (-i, i - m), [D(m - i)], [D(i)]
    if 2 * i < m - 1:
        yield (i - m, -i), [D(m - i)], [D(i + 1)]
    if m + 1 - i < n:
        yield (i, i - m - 1), [R(i)], [R(i - 1)]
        yield (i - m - 1, i), [S(i), R(i - 1)], [S(i - 1), R(i)]
    if 2 * i < m:
        j = m - i
        yield (j + 1, -i), [R(j)], [R(j - 1)]
        yield (-i, j + 1), [S(j), R(j - 1)], [S(j - 1), R(j)]


vals = range(-2, 3)


@cache
def swap(a, b, atom):
    out = Counter()
    h = a - b
    for i in range(h + 1) if h >= 0 else range(h + 1, 0):
        if abs(a - i) + abs(b + i) == abs(a) + abs(b):
            out[a - i, b + i] += 1 if h >= 0 else -1
    if atom:
        out[a, b] -= 1
    return [(i, j, c) for (i, j), c in out.items() if c]


@cache
def flip(s, atom):
    if s > 0:
        return [(None, None, 1)]
    out = []
    for i in vals:
        if i >= 0 and not atom:
            out.append((i, i, 1))
        if i > 0:
            out.append((i, -i, 1))
        if i <= 0 and atom:
            out.append((i, i, -1))
    return out


@cache
def cross(h, r, l, atom):
    """Output letter, outgoing predecessor, returning successor, coefficient."""

    if l is None:
        return [(h, None, None, 1)]
    if r is None:
        return [(right, None, left, c) for left, right, c in swap(h, l, atom)]
    return [
        (right, d, left, c * b)
        for d in vals
        for z, y, c in swap(d, h, atom)
        if y == r
        for left, right, b in swap(z, l, atom)
    ]


def take(h, r, l):
    if l is None:
        return [(None, None, h, 1)]
    if h == r:
        return [(None, None, l, 1)]
    return []


def tail(h, state):
    """Parse 0* (1 | 20)* 2* in the reversed tail. Reject final state 3."""
    if h == 0 and state == 0:
        yield 0, 0, 1
    if h == 1 and state in (0, 1):
        yield 1, 0, 1
    if h == 2 and state in (0, 1, 2):
        yield 2, 1, 1
    if h == 2 and state in (0, 1):
        yield 3, 0, -1
    if h == 0 and state == 3:
        yield 1, 0, 1


def start(sa, sb, atom):
    return {
        (r, l, t, u, 0, 0): c * d
        for r, l, c in flip(sa, atom)
        for t, u, d in flip(sb, atom)
    }


def step(V, h, mark, atom):
    """Two pairs of carriers, tail parser and normalized count of twos."""
    out = Counter()
    for (r, l, t, u, s, k), c in V.items():
        k -= int(h == 2)
        if mark == 1:
            for _, v, w, z in take(h, r, l):
                out[v, w, t, u, s, k] += c * z
        else:
            for g, i, j, z in cross(h, r, l, atom):
                if mark == 2:
                    for _, a, b, d in take(g, t, u):
                        out[i, j, a, b, s, k] += c * z * d
                else:
                    for f, a, b, d in cross(g, t, u, atom):
                        for ns, inc, e in tail(f, s):
                            out[i, j, a, b, ns, k + inc] += c * z * d * e
    return {key: c for key, c in out.items() if c}


class Split(Exception):
    pass


class A:
    """Affine integer on N^4. Only decide comparisons valid on the whole domain."""

    def __init__(self, c, *v):
        self.c = c
        self.v = v or (0, 0, 0, 0)

    def __bool__(self):
        raise TypeError("use an explicit affine comparison")

    def __add__(self, t):
        if type(t) == int:
            return A(self.c + t, *self.v)
        return A(self.c + t.c, *(x + y for x, y in zip(self.v, t.v)))

    __radd__ = __add__

    def __neg__(self):
        return A(-self.c, *(-x for x in self.v))

    def __sub__(self, t):
        return self + (-t)

    def __rsub__(self, t):
        return t + (-self)

    def __mul__(self, t):
        assert type(t) == int
        return A(self.c * t, *(t * x for x in self.v))

    __rmul__ = __mul__

    def __abs__(self):
        return -self if self < 0 else self

    def __repr__(self):
        return str((self.c,) + self.v)

    def pos(self):
        if self.c >= 0 and min(self.v) >= 0:
            return True
        if self.c < 0 and max(self.v) <= 0:
            return False
        raise Split(self)

    def __lt__(self, t):
        return not (self - t).pos()

    def __le__(self, t):
        return (t - self).pos()

    def __gt__(self, t):
        return not (t - self).pos()

    def __ge__(self, t):
        return (self - t).pos()

    def __eq__(self, t):
        if not isinstance(t, (int, A)):
            return False
        x = self - t
        if not any(x.v):
            return x.c == 0
        if x.c > 0 and min(x.v) >= 0 or x.c < 0 and max(x.v) <= 0:
            return False
        raise Split(x)


def bounds(n, w):
    """Return (dominant entry, mark, run length) in descending position order."""
    assert all(1 <= abs(x) <= n for x in w) and abs(w[0]) != abs(w[1])
    a, b = w
    m1, m2 = 1, 2
    if abs(a) > abs(b):
        a, b = b, a
        m1, m2 = 2, 1
    p, q, r = abs(a) - 1, abs(b) - abs(a) - 1, n - abs(b)
    # Left descent coordinates from inverse word
    xa = m1 if a > 0 else -m1
    xb = m2 if b > 0 else -m2
    db = int(b < 0)
    d2 = int(q > 0 and b > 0)
    da = int(a < 0) if q > 0 else int((xa < 0, xa) > (xb < 0, xb))
    d1 = int(p > 0 and a > 0)
    assert max(db + d2 + da + d1, db + d2 + da, db + d2, db) <= 2
    return [
        (0, 0, r),
        (db, m2, A(1)),
        (db + d2, 0, q),
        (db + d2 + da, m1, A(1)),
        (db + d2 + da + d1, 0, p),
    ]


def length(n, w):
    a, b = w
    return (
        (a - 1 if a > 0 else 2 * n + a)
        + (b - 1 if b > 0 else 2 * n + b)
        - (int(abs(a) < abs(b)) if b > 0 else 1 + int(abs(a) > abs(b)))
    )


@cache
def pumped(sa, sb, atom, pattern):
    V = start(sa, sb, atom)
    for h, k, c in pattern:
        for _ in range(c):
            V = step(V, h, k, atom)
        # Every longer run starts with the same vector after four steps.
        if c == 4:
            assert V == step(V, h, k, atom)
    return V


def clip(c):
    for i in range(4):
        if c == i:
            return i
    assert c >= 4
    return 4


def affterms(n, m, w, atom):
    s = 1 if atom else -1
    B = bounds(n, w)
    assert sum(c * h for h, k, c in B) == m
    a = sum((c for h, k, c in B if h == 2), A(0))
    V = pumped(
        s * (1 if w[0] > 0 else -1),
        s * (1 if w[1] > 0 else -1),
        atom,
        tuple((h, k, clip(c)) for h, k, c in B),
    )
    terms = Counter()
    for (r, x, t, y, state, k), c in V.items():
        if state == 3:
            continue
        assert r is None and t is None
        terms[s * x, s * y, k] += c * (-1) ** (
            abs(x) + abs(y)
        )  # omit overall sign (-1)^m
    out = []
    for (x, y, k), c in terms.items():
        if c:
            r = a + k
            b = m - abs(x) - abs(y) - r
            assert 0 <= r <= b <= n - 2
            out.append((x, y, r, b, c))
    return out


def entry(n, m, T, i, j):
    """Pull back a coordinate through horizontal and then vertical reduction."""
    if not (1 - n <= i <= n and 2 - n <= j <= n - 1):
        return 0

    def raw(a, b):
        assert abs(a) + abs(b) == m
        z = 0
        for x, y, l, h, c in T:
            if (
                (x > 0 and a < x)
                or (x < 0 and a > x)
                or (y > 0 and b < y)
                or (y < 0 and b > y)
            ):
                continue
            if l <= abs(a) - abs(x) <= h:
                z += c
        return z

    def reduced(a):
        z = raw(a, j)
        if m >= n - 1:
            # d^(1-n) contributes to both signs in every height except n-1, where offset 0
            if j == n - 1:
                z -= raw(a, 1 - n)
            else:
                u = m - (n - 1)
                z -= raw(u if a >= 0 else -u, 1 - n)
        if m >= n and j > 0:
            u = m - n
            x = u if a >= 0 else -u
            z += raw(x, -n) - raw(x, n)
        return z

    return reduced(i) - (reduced(-n) if i == n else 0)


def case(zone, e, a, b, c, d, rev):
    """Check one orthant for both matrices, with row and column indices I,J."""
    h = a + b + c
    t = d if zone == 2 else A(0)
    H = h + t
    m = 2 * H + e
    n = m + 2 + d if zone == 0 else m + 1 if zone == 1 else m - t
    if n < 2 or m == 0 or m >= 2 * n:
        return
    I, J = t + a, t + a + b
    if rev:
        I, J = J, I
    rows = list(forms(n, m, H, I))
    cols = list(forms(n, m, H, J))
    for iw, (w, _, _) in enumerate(cols):
        L = length(n, w)
        for atom in (0, 1):
            T = affterms(n, m, w, atom)
            coefficients = {}

            def get(i, j):
                key = (repr(i), repr(j))
                if key not in coefficients:
                    coefficients[key] = entry(n, m, T, i, j)
                return coefficients[key]

            for iv, (v, p, q) in enumerate(rows):
                z = sum(get(i, j) for i, j in p) - sum(get(i, j) for i, j in q)
                if I == J and iv == iw:
                    assert abs(z) == 1, (zone, n, m, v, w, z)
                elif z:
                    diff = (length(n, v) - L) * (1 if atom else -1)
                    if diff > 0:
                        continue
                    assert (
                        diff == 0
                        and atom
                        and m == n
                        and m == 2 * H + 1
                        and v == (-n, 1 - n)
                        and w == (H + 2, -H)
                    ), (zone, n, m, v, w, atom, z, diff)


def run(zone, e, rev, box):
    # u >= 0 encodes the ray [u,infinity). -u-1 encodes the point u.
    global count
    a = [
        A((u if u >= 0 else -u - 1), *(int(u >= 0 and i == j) for j in range(4)))
        for i, u in enumerate(box)
    ]
    try:
        case(zone, e, *a, rev)
    except Split as exc:
        x = exc.args[0]
        if min(x.v) < 0 < max(x.v):
            raise
        i = next(i for i, t in enumerate(x.v) if t)
        u = box[i]
        assert u >= 0, (box, x)
        for val in (-u - 1, u + 1):
            B = list(box)
            B[i] = val
            run(zone, e, rev, B)
    else:
        count += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    total = 0
    print("zone parity reverse leaves")
    for zone, e, rev in product(range(3), range(2), range(2)):
        count = 0
        run(zone, e, rev, [0] * 4)
        print(zone, e, rev, count, flush=True)
        total += count
    print("PASS", total, "leaves,", pumped.cache_info().currsize, "transfer patterns")

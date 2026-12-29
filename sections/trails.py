"""Weight path bounds for the signed flag calculation. All tests use integers."""

from collections import Counter
from functools import lru_cache


def root_data(kind, n):
    """Rows of the Cartan matrix pair simple coroots with simple roots."""
    a = [[2*(i == j) - (abs(i-j) == 1) for j in range(n)] for i in range(n)]
    d = [1] * n
    if kind == "B":
        a[-1][-2] = -2
        d[:-1] = [2] * (n-1)
    if kind == "C":
        a[-2][-1] = -2
        d[-1] = 2
    if kind == "D":
        a[-1][-2] = a[-2][-1] = 0
        a[-1][-3] = a[-3][-1] = -1
    if kind == "F":
        a[2][1] = -2
        d[:2] = [2, 2]
    if kind == "E":
        a[-1][-2] = a[-2][-1] = 0
        a[-1][2] = a[2][-1] = -1
    assert all(d[i]*a[i][j] == d[j]*a[j][i] for i in range(n) for j in range(n))
    return tuple(map(tuple, a)), tuple(d)


def unit(n, i):
    return tuple(int(k == i) for k in range(n))


def replace(x, j, a):
    return x[:j] + (a,) + x[j+1:]


def reflect(a, x, j):
    return tuple(z-row[j]*x[j] for z, row in zip(x, a))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def parabolic_word(a, cuts):
    """Greedily reach the antidominant chamber in the coordinates of weights."""
    t = tuple(int(i in cuts) for i in range(len(a)))
    result = []
    while max(t) > 0:
        j = next(j for j, x in enumerate(t) if x > 0)
        result.append(j)
        t = reflect(a, t, j)
    return result


def signed_word(kind, n, cuts):
    """Word and color rule of classical.md. Nodes in cuts are zero-based."""
    a, _ = root_data(kind, n)
    u = cuts[-1] + 1
    order = list(range(n))
    if kind == "D" and n % 2:
        order[-1], order[-2] = order[-2], order[-1]
    prefix = parabolic_word(a, [u-1])
    colors = [next((j for j, p in enumerate(cuts) if order[x] <= p),
                   len(cuts)-1) for x in prefix]
    ends = [0] + [u-1-p for p in reversed(cuts[:-1])] + [u]
    suffix = []
    for r in range(1, len(ends)-1):
        for v in range(ends[r]+1, ends[r+1]+1):
            for k in range(1, ends[r]+1):
                j = v-k
                t = next(t for t in range(1, len(ends)-1)
                         if k <= ends[t] and j > u-ends[t+1])
                suffix.append(order[j-1])
                colors.append(len(cuts)-1-t)
    result = prefix + suffix
    assert set(colors) == set(range(len(cuts)))
    assert len(result) == len(parabolic_word(a, cuts))
    return tuple(result), tuple(unit(len(cuts), j) for j in colors)


def bounds(a, w, i):
    """Compare paths in V(omega_i) to the denominator extremal path.

    Track the numerator excess in the simple-root basis. Its coordinates
    are between zero and the difference of the backward and forward
    greedy bounds of Berenstein-Zelevinsky, Prop. 9.3.
    """
    n = len(a)
    weights = [unit(n, i)]
    delta = tuple(-x for x in weights[0])
    for j in w:
        assert weights[-1][j] >= 0
        weights.append(reflect(a, weights[-1], j))
        delta = replace(delta, j, delta[j]-dot(a[j], delta))
    assert max(weights[-1]) <= 0 and min(delta) >= 0
    upper = [delta]
    for k in reversed(range(len(w))):
        j = w[k]
        excess = upper[-1]
        mu = weights[k+1][j] + dot(a[j], excess)
        upper.append(replace(excess, j, excess[j]+max(0, -mu)-weights[k][j]))
    upper.reverse()
    assert upper[0] == (0,)*n
    return weights, upper


@lru_cache(maxsize=65536)
def norm_terms(a, d, delta):
    linear = tuple(x*y for x, y in zip(d, delta))
    quad = sum(v*dot(row, delta) for v, row in zip(linear, a) if v)
    return linear, quad


def check_minor(a, d, w, colors, i):
    """Return row-wise largest losses over a superset of contributing trails."""
    weights, upper = bounds(a, w, i)
    m = len(colors[0])
    states = {(0,)*len(a): ((0,)*m, 1)}
    for k, (j, color) in enumerate(zip(w, colors)):
        c = weights[k][j]  # denominator exponent
        nxt = {}
        for delta, (score, count) in states.items():
            for z in range(min(upper[k+1][j], delta[j]+c)+1):
                new = replace(delta, j, z)
                if new not in nxt:
                    # Every weight has norm at most the highest weight norm.
                    linear, quad = norm_terms(a, d, new)
                    if 2*dot(linear, weights[k+1]) + quad > 0:
                        continue
                reward = z-delta[j]  # denominator minus numerator exponent
                v = tuple(x+reward*y for x, y in zip(score, color))
                total = count
                if new in nxt:
                    best, old = nxt[new]
                    v = tuple(map(max, v, best))
                    total += old
                nxt[new] = v, total
        states = nxt
    return sum(upper[-1])+1, states[upper[-1]]


def run(nmax):
    for kind in "BCD":
        totals = Counter()
        for n in range(4 if kind == "D" else 2, nmax+1):
            a, d = root_data(kind, n)
            for mask in range(1, 1 << n):
                if kind == "D" and mask & (1 << (n-2)):
                    continue  # omit neither spin node or just the final one
                cuts = tuple(i for i in range(n) if mask & (1 << i))
                w, colors = signed_word(kind, n, cuts)
                totals["types"] += 1
                for col, i in enumerate(cuts):
                    r, (loss, count) = check_minor(a, d, w, colors, i)
                    target = unit(len(cuts), col)
                    assert count > 0 and r >= 2
                    assert all(x <= r*y for x, y in zip(loss, target))
                    if sum(loss) != r-1:
                        assert kind == "D" and i == n-1 and sum(loss) == r
                        totals["slack"] += 1
                    totals["minors"] += 1
                    totals["paths"] += count
        print(kind, "through rank", nmax, dict(totals))


if __name__ == "__main__":
    run(7)

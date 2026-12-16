"""Small quantum Chevalley spectra on related symplectic Grassmannians."""

import sympy as S
from verify_ig import first
from itertools import combinations, product


def analyze(k, n):
    def minimal(y):
        return tuple(sorted(y[:k], key=lambda i: (i < 0, i))) + tuple(
            sorted(abs(x) for x in y[k:])
        )

    W = []
    for v in combinations(range(1, n + 1), k):
        for signs in product((1, -1), repeat=k):
            W.append(
                minimal(
                    [x * y for x, y in zip(v, signs)]
                    + [x for x in range(1, n + 1) if x not in v]
                )
            )
    h = [len(first(w)) for w in W]
    N = len(W)
    A = S.zeros(N)
    index = 2 * n + 1 - k
    for c, w in enumerate(W):
        for i in range(k):
            for j in range(i, n):
                for sign in [1, -1] if j > i else [-1]:
                    b = list(w)
                    b[i], b[j] = sign * w[j], sign * w[i]
                    d = 1 if i == j or j >= k else 1 - sign
                    if not d:
                        continue
                    r = W.index(minimal(b))
                    if h[r] in (h[c] + 1, h[c] + 1 - index * d):
                        A[r, c] += d
    if (k, n) == (4, 5):
        assert [sum(d % index == j for d in h) for j in range(index)] == [
            12,
            11,
            12,
            11,
            12,
            11,
            11,
        ]
        # Compress the grading to the zero ideal using the Poincare form.
        J = S.eye(N)[[W.index(minimal([-x for x in w])) for w in W], :]
        assert (J * A).is_symmetric()
        eig = {}
        for v in A.nullspace():
            residues = {d % index for d, y in zip(h, v) if y}
            assert len(residues) == 1
            eig[residues.pop()] = v
        V = S.Matrix.hstack(*(eig[j] for j in (0, 2, 4)))
        assert max(h) == 18
        mu = S.diag(*[d - 9 for d in h])
        D = (V.T * J * V).inv() * V.T * J * mu * V
        assert D == S.diag(-S.Rational(1, 4), 0, S.Rational(1, 4))
        print("IG(4,10) central residues 0 2 4, compressed grading -1/4 0 1/4")
    p = A.charpoly().as_poly()
    zero = min(x[0] for x in p.monoms())
    assert p.gcd(p.diff()).degree() == max(0, zero - 1)
    assert not zero or N - A.rank() == zero
    print(
        f"IG({k},{2 * n}) rank {N} index {index} zero multiplicity and nullity {zero}, other roots simple"
    )
    return zero


def central():
    # Positive roots for the chain, with indices 0, 1, 2.
    roots = [
        tuple(int(i <= k <= j) for k in range(3)) for i in range(3) for j in range(i, 3)
    ]

    def chi(x, y):
        return sum(a * b for a, b in zip(x, y)) - x[0] * y[1] - x[1] * y[2]

    triples = {
        a
        for a in product(roots, repeat=3)
        if all(chi(a[i], a[j]) == 0 for i in range(3) for j in range(i))
    }
    start = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    seen = {start}
    queue = [start]
    for a in queue:
        for i in range(2):
            x, y = a[i : i + 2]
            z = tuple(u - chi(x, y) * v for u, v in zip(x, y))
            if z not in roots:
                z = tuple(-v for v in z)
            b = a[:i] + (y, z) + a[i + 2 :]
            assert b in triples
            if b not in seen:
                seen.add(b)
                queue.append(b)
    assert seen == triples
    print(
        "central A3 semiorthonormal triples up to signs",
        len(triples),
        "right-mutation orbits 1",
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for k, n, expected in [(3, 5, 0), (3, 6, 0), (3, 7, 4), (4, 5, 3), (5, 5, 2)]:
        assert analyze(k, n) == expected
    central()

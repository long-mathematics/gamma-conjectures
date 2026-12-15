"""Finite audit of the inverse formula using untruncated characters."""

from layers import chosen, degree, original, norm, first, dem, desc, inverse, Counter, S
from matching import A, affterms, entry, forms, length


def projected_atom(w):
    """Full atom, then shifted Weyl sorting. Return top Schur coefficients."""
    ld = desc(inverse(w))
    lam = tuple(sum(ld[i:]) for i in range(len(w)))
    terms = Counter({lam: 1})
    for j in first(w):
        result = dem(terms, j)
        result.subtract(terms)
        terms = Counter({a: c for a, c in result.items() if c})
    out = Counter()
    for a, c in terms.items():
        if norm(a) < sum(lam) or any(x < 0 for x in a[2:]):
            continue
        z = [x - i for i, x in enumerate(a[2:])]
        if len(set(z)) < len(z):
            continue
        inv = sum(y > x for i, x in enumerate(z) for y in z[i + 1 :])
        tail = [x + i for i, x in enumerate(sorted(z, reverse=True))]
        r = tail.count(2)
        s = r + tail.count(1)
        out[a[0], a[1], r, s] += c * (-1) ** (inv + r + s)
    return {k: c for k, c in out.items() if c}


def audit(n):
    labels = chosen(n)
    raw, T, X = original(n, labels)
    for m in range(1, 2 * n):
        V = [w for w in labels if degree(w) == m]
        f = [p for p in raw if norm(p) == m]
        rows = [
            (w, [p.count(a) - q.count(a) for a in f])
            for i in range(max(0, m - n), m // 2 + 1)
            for w, p, q in forms(n, m, m // 2, i)
        ]
        assert len(rows) == len(dict(rows)) == len(f) == len(V)
        F = S.Matrix([dict(rows)[w[:2]] for w in V])
        I, J = [raw.index(p) for p in f], [labels.index(w) for w in V]
        D = F * X[I, J]
        assert D.is_diagonal() and all(abs(x) == 1 for x in D.diagonal())
        for w in V:
            assert length(n, w[:2]) == len(first(w))
            terms = affterms(A(n), A(m), w[:2], 0)
            for a, b in f:
                assert (-1) ** m * entry(A(n), A(m), terms, A(a), A(b)) == T[
                    raw.index((a, b)), labels.index(w)
                ]
            atoms = affterms(A(n), A(m), w[:2], 1)
            assert {
                (x, y, r.c, s.c): c * (-1) ** m for x, y, r, s, c in atoms
            } == projected_atom(w)
    print("PASS", n, len(labels) - 1, "positive-degree labels", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for n in range(2, 8):
        audit(n)

"""Construct the raw permutation path. Replay it on the original Euler lattices."""
import sys
from layers import S, data, certify, norm
from flag import word


def normal(block, n):
    """Return swaps (zero-based) taking a centred degree block to normal order."""
    block = list(block)
    m = norm(block[0])
    moves = []

    def cross(j):
        block[j], block[j+1] = block[j+1], block[j]
        moves.append(j)

    def bring(t, i):
        j = block.index(t)
        while j < i:
            cross(j)
            j += 1
        while j > i:
            cross(j-1)
            j -= 1

    anchor = (n, m-n) if n <= m <= 2*n-2 else None
    if anchor:
        bring(anchor, len(block)-1)
    pairs = {t for t in block if t[::-1] in block}
    heads = [t for i, t in enumerate(block) if t != anchor and
             (t not in pairs or i < block.index(t[::-1]))]
    for i, t in enumerate(heads):
        bring(t, i)
    # Make the lexicographically smaller partner the first one.
    for t in heads:
        if t in pairs and t > t[::-1]:
            bring(t, block.index(t[::-1])-1)
            cross(block.index(t))
            bring(t[::-1], 0)
    for i, t in enumerate(sorted(t if t not in pairs else min(t, t[::-1]) for t in heads)):
        bring(t, i)
    ends = [t for t in pairs if t >= t[::-1]]
    for i, t in enumerate(sorted(ends, key=lambda t: (abs(t[0]-t[1]), t)), len(heads)):
        bring(t, i)
    return block, moves


def path(n, common, raw):
    """Zero-based swaps from the common order to the original raw order."""
    moves = []
    offset = 0
    stable = sorted(raw, key=norm)
    for m in range(2*n):
        a, u = normal([t for t in common if norm(t) == m], n)
        b, v = normal([t for t in stable if norm(t) == m], n)
        assert a == b
        moves.extend(offset+j for j in u + v[::-1])
        offset += len(a)
    moves.extend(j-1 for j in reversed(word(len(raw), [raw.index(t) for t in stable])))
    return moves


def normalized(G, P):
    """Correct the raw lifts by forward elimination over the integers."""
    gram = [list(map(int, row)) for row in (P.T*G*P).tolist()]
    cols = [list(map(int, row)) for row in P.T.tolist()]
    for i, row in enumerate(gram):
        assert row[i] == 1
        for j in range(i+1, len(gram)):
            c = gram[j][i]
            if c:
                gram[j] = [x-c*y for x, y in zip(gram[j], row)]
                cols[j] = [x-c*y for x, y in zip(cols[j], cols[i])]
    B = S.Matrix(cols).T
    H = B.T*G*B
    assert H.is_upper and all(x == 1 for x in H.diagonal())
    return B


def replay(n):
    common = []
    certify(n, witness=common)
    raw, _, G, _, D = data(n)
    moves = path(n, common, raw)
    # Reverse echelon on the pullback computes intersections without row formulas.
    R, piv = D[::-1, :].T.rref()
    assert len(piv) == D.cols
    P = R.T[::-1, ::-1]
    assert all(x.is_Integer for x in P)

    for name, B in [('ambient', normalized(G, S.eye(len(raw)))),
                    ('plane', normalized(G, P)), ('line', normalized(G, S.eye(len(raw))[:, :2*n]))]:
        # Track from the known V(0) basis backwards. Each pair stores a
        # column and its Euler covector. Only two records change per swap.
        pivots = [None]*len(raw)
        E = B.T*G
        for i in range(B.cols):
            assert all(x.is_Integer for x in B[:, i])
            v = list(map(int, B[:, i]))
            k = max(j for j, a in enumerate(v) if a)
            assert pivots[k] is None
            pivots[k] = (v, list(map(int, E[i, :])))
        def sub(a, c, b):
            return tuple([x-c*y for x, y in zip(u, v)] for u, v in zip(a, b))
        changes = 0
        order = list(range(len(raw)))
        for j in reversed(moves):
            a, b = pivots[j:j+2]
            s, t = order[j:j+2]
            order[j:j+2] = t, s
            if b is None or a is None:
                if b is None or not b[0][s]:
                    pivots[j:j+2] = b, a
                continue
            assert a[0][s] and b[0][t] and not a[0][t]
            c = sum(x*y for x, y in zip(a[1], b[0]))
            if not b[0][s]:
                pivots[j:j+2] = b, sub(a, c, b)
            else:
                assert b[0][s] == a[0][s]*c
                pivots[j:j+2] = sub(b, c, a), a
            changes += 1
        assert [raw[i] for i in order] == common
        for j, v in enumerate(pivots):
            if v:
                assert v[0][order[j]] and not any(v[0][i] for i in order[j+1:])
        print(name, changes, 'changes verified')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for rank in sys.argv[1:]:
        replay(int(rank))

"""Exact regression tests for the twist and polygon words. No third-party imports."""
from math import comb


def twist_word(n):
    """Positive letters, one-based. Start at the residual-first collection."""
    d = n - 1
    size = 2*n*d
    for i in range(d):
        yield from range(d+i, i, -1)  # B_0 to the front
    for _ in range(d):
        yield from range(1, size)     # inverse Serre on each entry
    yield from range(1, d)            # residual rotation


def chi(n, first, second):
    # Hom bundles on Gr(2,2n), minus the Pluecker hyperplane correction.
    # Pairs are x,y for Sym^(y-x-1) U^*(x). The formula includes negative twists.
    x, y = first
    u, v = second
    def h(t):
        if t >= 0:
            return comb(2*n-1+t, 2*n-1)
        if t <= -2*n:
            return -comb(-1-t, 2*n-1)
        return 0
    def ambient(z):
        return h(u-x-z)*h(v-y-z)-h(v-x-z)*h(u-y-z)
    return ambient(0)-ambient(1)


def mutate(gram, columns, word):
    # Columns store pairings with the original collection in the first slot.
    for letter in word:
        a, b = abs(letter)-1, abs(letter)
        c = gram[a][b]
        i, j = (a,b) if letter > 0 else (b,a)
        if c:
            for matrix in (gram, columns):
                for row in matrix:
                    row[i] -= c*row[j]
            gram[i] = [x-c*y for x,y in zip(gram[i],gram[j])]
        for matrix in (gram, columns):
            for row in matrix:
                row[i], row[j] = row[j], row[i]
        gram[i], gram[j] = gram[j], gram[i]
        assert gram[a][a] == gram[b][b] == 1 and gram[b][a] == 0


def check_twist(n):
    d = n-1
    raw = [(i, i+j+1) for i in range(2*n-1) for j in range(d+(i<d))]
    size = len(raw)
    assert size == 2*n*d
    gram = [[chi(n,u,v) for v in raw] for u in raw]
    assert all(row[i] == 1 and not any(row[:i]) for i,row in enumerate(gram))
    # Mutate into the residual-first list and back around the twist word.
    front = [-j for i in range(d) for j in range(i*(d+1)+d,i,-1)]
    twist = list(twist_word(n))
    assert len(twist) == 2*d**3+3*d**2-1
    columns = [row[:] for row in gram]
    mutate(gram, columns, front+twist+[-j for j in reversed(front)])
    for j,(x,y) in enumerate(raw):
        target = [chi(n,u,(x+1,y+1)) for u in raw]
        actual = [row[j] for row in columns]
        assert actual == target or actual == [-v for v in target]
    print('Sp', 2*n, 'size',size,'positive',len(twist))


def crossings(r, word):
    order = list(range(r))
    counts = {}
    for j in word:
        pair = tuple(sorted(order[j-1:j+1]))
        counts[pair] = counts.get(pair,0)+1
        order[j-1],order[j] = order[j],order[j-1]
    return order, counts


def check_polygon(r):
    original = list(range(-((r-1)//2), r//2+1))
    target = sorted(original, key=lambda x:(abs(x),-x))
    order = original[:]
    sort = []
    for i,x in enumerate(target):
        j = order.index(x)
        sort.extend(range(j,i,-1))
        order.insert(i,order.pop(j))
    odd = list(range(1,r,2))
    even = list(range(2,r,2))
    cycle = list(range(1,r))
    # Reduced-factor argument in the proof, not just permutation equality.
    prefix = sort + ([] if r%2 else [r-1])
    perm, counts = crossings(r,prefix)
    assert perm[-1] == 0 and all(v == 1 for v in counts.values())
    suffix = [x-1 for x in perm[:-1]]
    reduced = sum(a>b for i,a in enumerate(suffix) for b in suffix[i+1:])
    assert len(prefix) == len(cycle)+reduced
    assert crossings(r,sort+odd+even) == crossings(r,cycle+sort)


if __name__ == '__main__':
    for r in range(2,101):
        check_polygon(r)
    print('Polygon factors passed for 2 through 100')
    for n in range(2,13):
        check_twist(n)

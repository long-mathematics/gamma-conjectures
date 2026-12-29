"""Test the chain grading and the explicit two-spin obstruction."""

from trails import bounds, check_minor, parabolic_word, reflect, root_data, unit


def opposition(a):
    n = len(a)
    w = parabolic_word(a, range(n))
    stars = []
    for i in range(n):
        v = unit(n, i)
        for j in w:
            v = reflect(a, v, j)
        stars.append(v.index(-1))
    return stars


def make_chain(a, star, cuts, u, chains):
    n = len(a)
    w = parabolic_word(a, [u])
    preliminary = [u] * n
    suffix, colors = [], []
    for chain in chains:
        assert a[u][chain[-1]] < 0
        size = len(chain) + 1
        nodes = [j for j in chain if j in cuts]
        if not nodes:
            continue
        limits = [chain.index(j)+1 for j in nodes]
        for index, v in enumerate(chain, 1):
            preliminary[v] = next((j for b, j in zip(limits, nodes)
                                   if b >= index), u)
        ends = [0] + [size-p for p in reversed(limits)] + [size]
        for r in range(1, len(ends)-1):
            for time in range(ends[r]+1, ends[r+1]+1):
                for k in range(1, ends[r]+1):
                    i = time-k
                    t = next(t for t in range(1, len(ends)-1)
                             if k <= ends[t] and i > size-ends[t+1])
                    suffix.append(star[chain[i-1]])
                    colors.append(nodes[-t])
    colors = [preliminary[star[j]] for j in w] + colors
    assert set(colors) == set(cuts)
    w.extend(suffix)
    assert len(w) == len(parabolic_word(a, cuts))
    return w, [unit(len(cuts), cuts.index(j)) for j in colors]


def check_chains(kind, n):
    a, d = root_data(kind, n)
    star = opposition(a)
    cases = minors = paths = 0
    for mask in range(1, 1 << n):
        cuts = tuple(i for i in range(n) if mask >> i & 1)
        if kind == "F":
            if not (1 in cuts or 2 in cuts):
                continue
            u = 1 if 1 in cuts else 2
            chains = [list(range(u)), list(range(3, u, -1))]
        else:
            u = 2
            if u not in cuts:
                continue
            chains = [[0, 1], list(range(n-2, 2, -1)), [n-1]]
        w, colors = make_chain(a, star, cuts, u, chains)
        for i in cuts:
            r, (loss, count) = check_minor(a, d, w, colors, i)
            assert loss == tuple((r-1)*(i == j) for j in cuts)
            assert count > 0
            minors += 1
            paths += count
        cases += 1
    print(f"{kind}{n} chain criterion: {cases} types, {minors} minors, {paths} paths.")


def spin_relation():
    a, _ = root_data("D", 5)
    w = parabolic_word(a, (3, 4))
    assert "".join(str(j+1) for j in w) == "43215321432534"
    names = "abcdefghijklmn"
    relation = [int(k in "dl") - int(k in "hn") for k in names]
    for i, num, den, sign in ((3, "", "dgjl", 1), (3, "n", "cdfil", 1),
                              (3, "kmn", "cdfgijl", -1), (4, "", "hkmn", -1)):
        weights, upper = bounds(a, w, i)
        assert sum(upper[-1])+1 == 5
        x = unit(5, i)
        end = reflect(a, x, i)
        for k, j in enumerate(w):
            diff = int(names[k] in num)-int(names[k] in den)
            power = weights[k][j]+diff
            assert power == 0 or power == 1 and x[j] == 1
            if power:
                x = reflect(a, x, j)
            end = reflect(a, end, j)
            relation[k] += sign*diff
        assert x == end
    assert not any(relation)
    print("D5: four nonzero spin trails, four-by-four relation q4/q5.")


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--e8"]:
        check_chains("E", 8)
        raise SystemExit
    spin_relation()
    check_chains("F", 4)
    check_chains("E", 6)
    check_chains("E", 7)

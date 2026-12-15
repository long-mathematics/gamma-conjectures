"""Generate the uniquely matched label-coordinate pairs in triangular order."""

from argparse import ArgumentParser
from collections import defaultdict, deque

from matching import forms


def pairs(n, m):
    """List (label, coordinate) pairs making the degree-m matrix upper triangular."""
    if n < 2 or not 0 <= m < 2 * n:
        raise ValueError("require n >= 2 and 0 <= m < 2n")
    if m == 0:
        return [((1, 2), (0, 0))]
    todo = {}
    owners = defaultdict(list)
    for i in range(max(0, m - n), m // 2 + 1):
        for w, p, q in forms(n, m, m // 2, i):
            assert w not in todo and len(set(p + q)) == len(p + q)
            todo[w] = {
                (a, b) for a, b in p + q if 1 - n <= a <= n and 2 - n <= b <= n - 1
            }
            for coord in todo[w]:
                owners[coord].append(w)
    leaves = deque(w for w, coords in todo.items() if len(coords) == 1)
    result = []
    while leaves:
        w = leaves.popleft()
        (coord,) = todo.pop(w)
        result.append((w, coord))
        for v in owners[coord]:
            if v in todo:
                todo[v].remove(coord)
                if len(todo[v]) == 1:
                    leaves.append(v)
    assert not todo and len(result) == len(owners)
    return result[::-1]


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rank", type=int)
    parser.add_argument("degree", type=int, nargs="?")
    args = parser.parse_args()
    if args.rank < 2 or (
        args.degree is not None and not 0 <= args.degree < 2 * args.rank
    ):
        parser.error("require rank >= 2 and 0 <= degree < 2*rank")
    for m in range(2 * args.rank) if args.degree is None else [args.degree]:
        for w, coord in pairs(args.rank, m):
            print(m, *w, *coord)

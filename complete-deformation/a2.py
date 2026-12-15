"""Exact type A2 check of travelling labels and both restricted words."""
from pathlib import Path
import sys

import sympy as S

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'parabolic-paths'/'checks'))
from verify_svk import SVK, bubbles, line, move, window


def check_flag(matrix, order):
    # The first j columns span exactly the first j coordinate axes in order.
    B = matrix[order, :]
    assert B.is_upper and all(abs(a) == 1 for a in B.diagonal())


def run():
    A = SVK('A2')
    A.check()
    start = [5, 4, 3, 2, 1, 0]
    end = [0, 1, 4, 2, 3, 5]
    word = bubbles(start, end)
    assert word == [5, 4, 3, 2, 1, 5, 4, 3, 2, 3, 5, 4, 5]
    raw = [line((i-j, j)) for j, group in enumerate([[0, 1, -1], [1, 0, 2]])
           for i in group]
    check_flag(A.CX(raw), end)
    labels = start.copy()
    X = S.eye(6)[:, start]
    planes = [A.selected([2-k])[::-1] for k in (1, 2)]
    assert planes == [[4, 1, 0], [3, 2, 0]]
    restricted = [[], []]
    for pos in word:
        for J, steps in zip(planes, restricted):
            if set(labels[pos-1:pos+1]) <= set(J):
                steps.append(sum(a in J for a in labels[:pos]))
        labels[pos-1], labels[pos] = labels[pos], labels[pos-1]
        X = move(X, A.g, [pos])
        check_flag(X, labels)
    assert labels == end
    print('A2 right mutations', *word)
    for k, (J, steps) in enumerate(zip(planes, restricted), 1):
        assert steps == [2, 1, 2]
        T = A.CX(window([line((0, 0))], k, 0, 2))
        assert not any(T[list(set(start)-set(J)), :])
        assert T[J, :] == S.Matrix([[0, 0, 1], [0, -1, -3], [1, 3, 6]])
        B = move(S.eye(3), A.g[J, J], steps)
        assert all(B[:, j] in (T[J, j], -T[J, j]) for j in range(3))
        print('plane', k, 'labels', *J, 'right mutations', *steps)


if __name__ == '__main__':
    run()

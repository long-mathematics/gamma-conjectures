"""Recover the two stages of the imaginary splitting in dimension seven."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path

from tuning7 import THIRD, level, source, supports


def selected(path, stage):
    rows = path.read_text().splitlines()
    assert len(rows) == 12122+445
    assert sha256(path.read_bytes()).hexdigest() == INPUT
    assert stage in ('imaginary', 'linear')
    return [tuple(map(int, row.split()[:3])) for row in rows if row.split()[3] == stage]


def analyze(X, i, j, R, fs, alternate=False):
    assert X.d == 7 and len(R) == 4
    # Recover the three limiting equalities in the height 2/3 polytope.
    J = set(range(X.m)) - set(R) - {i, j}
    for f in fs:
        F = X.faces[f]
        J = {k for k in J if sum((3 if u in R else 2)*x
                                 for u, x in zip(F, X.maps[f][k])) == 2}
    assert len(J) == 3
    f = next(f for f in fs if len(J.intersection(X.faces[f])) == 2)
    F = X.faces[f]
    M = X.maps[f]
    P = [t for t, v in enumerate(F) if v in R]
    B = [t for t, v in enumerate(F) if v in J]
    w, = [t for t, v in enumerate(F) if v not in R and v not in J]
    c = [M[i][t] for t in P]
    assert sorted(c) == [-1, -1, 1, 1] and all(M[i][t] == 0 for t in B+[w])
    K = [sum(M[k][t] for k in J) for t in range(X.d)]
    assert all(K[t] == 0 for t in B+[w]) and sorted(K) == [0]*5+[1, 1]
    assert sum(K[t]*M[i][t] for t in P) == 0

    # Each remaining vector has transverse coordinate 0 or +/-1.
    sides = {-1: [], 1: []}
    for k, U in enumerate(M):
        if k in J or k in R or k in (i, j):
            continue
        d = 3*sum(U[t] for t in P) + 2*sum(U[t] for t in B)
        if not U[w]:
            assert d < 0
        else:
            sides[U[w]].append((d, k))
    def peak(v):
        V = sorted(sides[v])
        assert V and (len(V) == 1 or V[-2][0] < V[-1][0])
        return V[-1]
    dp, p = peak(1)
    dm, q = peak(-1)
    a = dp+dm
    U = [x+y for x, y in zip(M[p], M[q])]
    A, C = sum(U[t] for t in P), sum(U[t] for t in B)
    D = (-1)**(sum(U[t] for t in P if M[i][t] < 0) % 2)
    assert a == 3*A + 2*C and a < 4
    if alternate:
        return a, A, C, D, p, q
    if a > 0:
        assert (a, A, C) in [(3, 1, 0), (2, 0, 1)]
    elif a == 0:
        assert A == C == 0
    form = ','.join(('+' if M[i][t] > 0 else '-') + str(F[t]) for t in P)
    tri = ','.join(map(str, sorted(J)))
    return a, A, C, D, form, tri, p, q


def check(X, i, j):
    assert i < j and tuple(-v for v in X.B[i]) == tuple(X.B[j])
    found = []
    for R, fs in supports(X, i, j).items():
        b = level(X, R, fs)
        assert b in (0, THIRD)
        if b > 0:
            row = analyze(X, i, j, R, fs)
            a, A, C, D, _, tri, p, q = row
            J = set(map(int, tri.split(',')))
            used = 0
            for f in fs:
                if len(J.intersection(X.faces[f])) != 2:
                    continue
                used += 1
                order = [f]+[g for g in fs if g != f]
                b, A1, C1, D1, p1, q1 = analyze(X, j, i, R, order, True)
                assert a == b and {p, q} == {p1, q1}
                power, rem = divmod(C-C1, 3)
                assert not rem and A1 == A+2*power
                assert D1 == D*(-1)**((power+A1) % 2)
            assert used == 6
            found.append(row)
    assert found
    return sorted(found)


def run(folder, path, details):
    at = source(folder/'smooth_fano_7d.gz')
    targets = selected(path, 'imaginary')
    assert len(set(targets)) == len(targets) == 445
    pairs = Counter()
    forms = Counter()
    for k, i, j in targets:
        rows = check(at(k), i, j)
        pairs[max(x[0] for x in rows)] += 1
        for row in rows:
            forms[row[:4]] += 1
            if details:
                print(k, i, j, *row, file=details)
    print('supports', sum(forms.values()))
    for key, n in sorted(forms.items()):
        print('a A C sign', *key, 'count', n)
    print('pairs', sum(pairs.values()))
    for a, n in sorted(pairs.items()):
        print('largest a', a, 'count', n)
    print('uniform obstruction', pairs[3]+pairs[2])
    print('linear test', sum(v for a, v in pairs.items() if a <= 0))


INPUT = 'a5242cc07b69d81faf7f2f4d9a61c275dcecd0fc1caa8dc03d091d72f1b633e3'


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ap = argparse.ArgumentParser()
    ap.add_argument('folder', type=Path)
    ap.add_argument('targets', type=Path)
    ap.add_argument('--details', type=argparse.FileType('w'))
    args = ap.parse_args()
    run(args.folder, args.targets, args.details)

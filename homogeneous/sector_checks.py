"""Replay the sector words in both directions. The fast checks need python-flint only."""
import json
from pathlib import Path
import sys

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'rank-seven'))
from replay import read, letters, unitriangular, backwards, finite_orbit, elliptic


# rank K, dimension, index, sector size, start, cut, length, central test
CASES = {
    'G2P2': (6, 5, 3, 2, -1, 6, 10, None),
    'F4P1': (24, 15, 8, 3, -4, 24, 351, None),
    'F4P2': (96, 20, 5, 19, -2, 15, 5088, (2, 1, 1)),
    'F4P3': (96, 20, 7, 13, -3, 48, 4013, (4, 20, 2048)),
    'F4P4': (24, 15, 11, 2, -6, 2, 377, (3, 3, 3)),
    'E6P2': (72, 21, 11, 6, -6, 6, 3600, (3, 36, 41472)),
    'E6P3': (216, 25, 9, 24, -4, 216, 25320, None),
    'B4P2': (24, 11, 6, 4, -3, 24, 357, None),
    'B4P3': (32, 12, 5, 6, -2, 0, 616, (3, 3, 3)),
    'B4P4': (16, 10, 8, 2, -4, 16, 159, None),
    'B5P2': (40, 15, 8, 5, -4, 40, 1079, None),
    'B5P3': (80, 18, 7, 11, -3, 0, 3945, (4, 6, 16)),
    'B5P4': (80, 18, 6, 13, -3, 7, 4003, (4, 2, 2)),
    'B5P5': (32, 15, 10, 3, -5, 0, 695, (4, 2, 2)),
    'B6P3': (160, 24, 9, 17, -4, 0, 15749, (40, 13, 26250)),
    'B6P4': (240, 26, 8, 30, -4, 240, 37108, None),
    'B6P5': (192, 25, 7, 27, -3, 3, 22072, (4, 6, 16)),
    'B6P6': (64, 21, 12, 5, -6, 2, 2835, (16, 4, 24)),
    'B7P3': (280, 30, 11, 25, -5, 11, 48320, (6, 15, 1296)),
    'B7P7': (128, 28, 14, 9, -7, 0, 11625, (4, 2, 2)),
    'B8P8': (256, 36, 16, 16, -8, 256, 46599, None),
    'D5P3': (80, 15, 6, 13, -3, 2, 3639, (4, 2, 2)),
    'D6P3': (160, 21, 8, 20, -4, 160, 13527, None),
    'D6P4': (240, 22, 7, 33, -4, 231, 31649, 'E7'),
    'D7P3': (280, 27, 10, 28, -5, 280, 43902, None),
    'E7P1': (126, 33, 17, 7, -9, 11, 11454, (2, 63, 1062882)),
    'E8P8': (240, 57, 29, 8, -15, 13, 42350, 'finite E8'),
    'C8P3': (448, 36, 14, 32, -7, 448, 131361, None),
    'D8P3': (448, 33, 12, 37, -6, 236, 115908, (16, 4, 24)),
    'E7P2': (576, 42, 14, 41, -7, 574, 174448, (4, 2, 2)),
    'B8P3': (448, 36, 13, 34, -6, 442, 122700, (7, 21, 16807)),
    'E6P4': (720, 29, 7, 101, -4, 707, 285977, 'wild 455'),
    'D9P3': (672, 39, 14, 48, -7, 672, 265672, None),
    'D7P5': (672, 30, 8, 84, -4, 672, 230236, None),
    'C9P3': (672, 42, 16, 42, -8, 672, 288764, None),
    'B7P6': (448, 33, 8, 56, -4, 448, 121611, None),
    'D7P4': (560, 30, 9, 60, -6, 540, 170904, 'indefinite 1280'),
    'B9P3': (672, 42, 15, 44, -7, 660, 260975, 'finite 256'),
}


def forward(G, T, word, signs):
    """Update the Gram matrix by congruence after each elementary operation."""
    n = T.nrows()
    V = fmpz_mat(n, n, [int(i == j) for i in range(n) for j in range(n)])
    e = G.tolist()
    signs = signs.copy()
    for step in word:
        j = abs(step)
        i = j-1
        a = e[i][j]
        signs[i], signs[j] = signs[j], signs[i]
        # The vector replaced and the one kept, before interchanging them.
        u, v = (i, j) if step > 0 else (j, i)
        for k in range(n):
            V[k, u] -= a*V[k, v]
            V[k, i], V[k, j] = V[k, j], V[k, i]
            e[k][u] -= a*e[k][v]
            e[k][i], e[k][j] = e[k][j], e[k][i]
        e[u] = [x-a*y for x, y in zip(e[u], e[v])]
        e[i], e[j] = e[j], e[i]
        assert e[j][i] == 0 and e[i][i] == e[j][j] == 1
    assert fmpz_mat(e) == V.transpose()*G*V
    assert all(T[i, j] == signs[j]*V[i, j] for i in range(n) for j in range(n))


def wild(E, change):
    """Identify the complete Euler form of the indefinite (4,5,5) star."""
    U = fmpz_mat(change)
    assert E.nrows() == E.ncols() == U.nrows() == U.ncols() == 13
    assert U.det() == 1
    R = fmpz_mat(13, 13)
    for i in range(13):
        R[i, i] = 1
    for start, stop in [(0, 3), (3, 7), (7, 11)]:
        R[start, 11] = R[start, 12] = -1
        for i in range(start, stop-1):
            R[i, i+1] = -1
    R[11, 12] = 2
    assert U.transpose()*E*U == R


def check(name, settings, scratch=None):
    n, f, r, s, p, cut, count, center = settings
    m = n-s*r
    assert m >= 0 and 0 <= cut <= n-m and p <= 0
    data = json.loads((HERE/'sectors'/(name+'.json')).read_text())
    assert [data[t] for t in ('name', 'N', 'dim', 'r', 'p', 'cut')] == [name, n, f, r, p, cut]
    if scratch is not None:
        raw = json.loads((scratch/(name+'.ref')).read_text())
        assert data['seed'] == json.loads((scratch/(name+'.seed')).read_text())
        assert all(raw[t] == data[t] for t in ('euler', 'twist'))
    G, L, D, Z = [read(n, data[key], width) for key, width in
                  [('euler', n), ('twist', n), ('seed', s), ('center', m)]]
    unitriangular(G)
    assert L.transpose()*G*L == G
    inv = L.inv(integer=True)
    assert (-1)**f*G*inv**r == G.transpose()
    M = []
    block = inv**(-p)*D
    for _ in range(r):
        M.extend(block.transpose().tolist())
        block = L*block
    T = fmpz_mat(M[:cut]+Z.transpose().tolist()+M[cut:]).transpose()
    assert abs(T.det()) == 1
    unitriangular(T.transpose()*G*T)
    if center == 'E7':
        elliptic(Z.transpose()*G*Z, data['tubular_change'], (1, 3, 3))
    elif center == 'finite E8':
        E = Z.transpose()*G*Z
        unitriangular(E)
        B = E+E.transpose()
        minors = [int(fmpz_mat([[B[i, j] for j in range(k)]
                                for i in range(k)]).det()) for k in range(1, m+1)]
        assert m == 8 and min(minors) > 0 and minors[-1] == 1
        assert list((-E.inv(integer=True)*E.transpose()).charpoly()) == [
            1, 1, 0, -1, -1, -1, 0, 1, 1]
    elif center == 'wild 455':
        wild(Z.transpose()*G*Z, data['star_change'])
    elif center == 'finite 256':
        E = Z.transpose()*G*Z
        unitriangular(E)
        B = E+E.transpose()
        minors = [int(fmpz_mat([[B[i, j] for j in range(k)]
                                for i in range(k)]).det()) for k in range(1, m+1)]
        assert m == 12 and min(minors) > 0 and minors[-1] == 256
        # Directed tree on eight vertices plus five disjoint edges.
        incidence = fmpz_mat(18, m)
        edges = [(0, 2), (0, 3), (8, 9), (0, 1), (10, 11), (12, 13),
                 (0, 4), (5, 1), (14, 15), (6, 1), (16, 17), (7, 1)]
        for j, (i, k) in enumerate(edges):
            incidence[i, j], incidence[k, j] = 1, -1
        assert incidence.transpose()*incidence == B
    elif center == 'indefinite 1280':
        # The comparison with the actual Stokes basis also uses quadrangle.py.
        E = Z.transpose()*G*Z
        unitriangular(E)
        B = E+E.transpose()
        C = -E.inv(integer=True)*E.transpose()
        assert m == 20 and B.det() == 1280
        assert C**10 == C**0
        assert (C+C**0).rank() == 12 and (C**5-C**0).rank() == 16
        # Two sign changes in the leading principal determinants.
        minors = [int(fmpz_mat([[B[i, j] for j in range(k)]
                                 for i in range(k)]).det()) for k in range(1, m+1)]
        assert all(minors)
        assert sum(a*b < 0 for a, b in zip([1]+minors, minors)) == 2
    elif center:
        finite_orbit(Z.transpose()*G*Z, center)
    else:
        assert not m
    word = list(letters(data['runs'], n))
    assert len(word) == data['length'] == count
    signs = backwards(G, T, word)
    forward(G, T, word, signs)
    print(name, 'columns', n, 'seeds', s, 'central', m, 'moves', count,
          'negative', signs.count(-1))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    scratch = Path(sys.argv[1]) if len(sys.argv)>1 else None
    for name, settings in CASES.items():
        check(name, settings, scratch)

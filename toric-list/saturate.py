"""An exact leading polynomial at a collision where all displacements are O(t)."""
import argparse
from collections import Counter
from hashlib import sha256
from math import prod
from pathlib import Path
from subprocess import check_output

from flint import ctx, fmpz_poly

from collision import Fan, minimum, read, roots, segment, supports
from sevenfold import source
from triangle7 import selected


def model(X, i, j):
    assert i < j and tuple(-a for a in X.B[i]) == tuple(X.B[j]) and supports(X, i, j)
    V = [int(k not in (i, j)) for k in range(X.m)]
    A = X.matrix(boundary=V, symbolic=True, slope=16)
    assert A == X.matrix(boundary=V, symbolic=True, slope=16, reverse=True)
    return A


def leading(A, exe):
    n = A[0].nrows()
    T = fmpz_poly([2, 1])
    Q = A[0].charpoly()
    Y = Q(T)
    L = min(i for i in range(n+1) if Y[i])
    assert L > 0 and Q == fmpz_poly([-2, 1])**L * T**(n-L)

    def bound(rows):
        return prod(3+sum(abs(int(x)) for row in group for x in row)
                    for group in zip(*(a.tolist() for a in rows)))

    bits = min(bound(A), bound([a.transpose() for a in A])).bit_length()
    txt = ' '.join(map(str, [n, len(A), L, bits])) + '\n'
    txt += '\n'.join(' '.join(map(str, a.entries())) for a in A)
    result = check_output([str(exe.resolve())], input=txt.encode())
    depth, *P = map(int, result.split())
    assert 0 <= depth <= n and len(P) == L+1 and P[L] == 4**(n-L)
    return fmpz_poly(P), depth


def resolve(X, i, j, exe):
    P, depth = leading(model(X, i, j), exe)
    lo, hi = minimum(X, i, j)
    pairs = roots(P)
    winner, = [z for z, m in pairs if z.imag == 0 and not (z.real > hi or z.real < lo)]
    assert next(m for z, m in pairs if z is winner) == 1
    other = [z.real for z, m in pairs if z is not winner]
    if any(a > hi for a in other):
        tag = 'failure-linear'
    else:
        assert all(a < lo for a in other)
        tag = 'Gamma-linear'
    return P, tag, depth


def interpolate(X, i, j, curve):
    V = [int(k not in (i, j)) for k in range(X.m)]
    P = segment(X, V, curve, max_slope=16)
    T = fmpz_poly([2, 1])
    R = [fmpz_poly([p[r] for p in P])(T) for r in range(max(p.degree() for p in P)+1)]
    L = min(k for k in range(X.n+1) if R[0][k])
    assert all(r+k >= L for r, v in enumerate(R) for k, a in enumerate(v.coeffs()) if a)
    return fmpz_poly([R[L-k][k] if L-k < len(R) else 0 for k in range(L+1)])


def controls(args):
    counts = Counter()
    rows = (Path(__file__).parent/'collision.log').read_text().splitlines()
    inputs = {d: read(args.folder, d) for d in (4, 5, 6)}
    seen = set()
    for row in rows:
        d, k, i, j, label, n = row.split()
        if n != '0':
            continue
        d, k, i, j = map(int, (d, k, i, j))
        assert (d, k, i, j) not in seen
        seen.add((d, k, i, j))
        X = Fan([d, k, *inputs[d][k]])
        P, tag, depth = resolve(X, i, j, args.exe)
        assert P == interpolate(X, i, j, args.curve) and tag == label
        counts[d, tag] += 1
        counts['depth'] = max(depth, counts['depth'])
        if args.details:
            print(d, k, i, j, tag, depth, P.degree(), file=args.details, flush=True)
    for (d, tag), total in sorted((k, v) for k, v in counts.items() if k != 'depth'):
        print(d, tag, total)
    print('tested', len(seen), 'maximum depth', counts['depth'])


def seven(args):
    at = source(args.folder/'smooth_fano_7d.gz')
    targets = selected(args.targets, 'linear')
    assert len(set(targets)) == len(targets) == 12122
    assert 0 <= args.part < args.parts
    for k, i, j in targets[args.part::args.parts]:
        X = at(k)
        P, tag, depth = resolve(X, i, j, args.exe)
        digest = sha256((' '.join(str(x) for x in P.coeffs())+'\n').encode()).hexdigest()
        print(k, i, j, tag, X.n, depth, P.degree(), digest, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ap = argparse.ArgumentParser()
    ap.add_argument('folder', type=Path)
    ap.add_argument('exe', type=Path)
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument('--controls', action='store_true')
    group.add_argument('--targets', type=Path)
    ap.add_argument('--curve', type=Path)
    ap.add_argument('--details', type=argparse.FileType('w'))
    ap.add_argument('--parts', type=int, default=1)
    ap.add_argument('--part', type=int, default=0)
    args = ap.parse_args()
    ctx.prec = 150
    if args.controls:
        controls(args)
    else:
        seven(args)

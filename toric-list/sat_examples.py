"""Examples with exact slopes known before reducing the matrices."""
from pathlib import Path
from random import Random
from subprocess import CalledProcessError
import sys

from flint import fmpz_mat
from saturate import leading

def example(L, n, exe):
    rng = Random(883+L+3*n)
    B = fmpz_mat(L, L)
    layers = [fmpz_mat(n, n) for j in range(L+1)]
    for i in range(n):
        layers[0][i, i] = 2 if i < L else -2
        if i >= L:
            if i+1 < n and (i-L) % 8 != 7:
                layers[0][i, i+1] = 1
            layers[1][i, i] = rng.randrange(-5, 6)
            continue
        for j in range(min(i+2, L)):
            a = rng.randrange(-9, 10) if j <= i else 1
            B[i, j] = a
            layers[1+i-j][i, j] = a
    # Integral shears obscure the initial block decomposition.
    for _ in range(min(n, 20)):
        i, j = rng.sample(range(n), 2)
        for A in layers:
            for k in range(n):
                A[i, k] += A[j, k]
            for k in range(n):
                A[k, j] -= A[k, i]
    P, depth = leading(layers, exe)
    assert P == 4**(n-L)*B.charpoly()
    print('model rank', n, 'positive rank', L, 'depth', depth, 'exact')

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    exe = Path(sys.argv[1])
    for L, n in [(1, 9), (2, 2), (5, 9), (7, 19), (12, 31), (21, 53),
                 (4, 256), (4, 257)]:
        example(L, n, exe)
    try:
        leading([fmpz_mat([[2, 1], [0, 2]]), fmpz_mat([[0, 0], [1, 0]])], exe)
    except CalledProcessError as e:
        assert e.returncode == 2
        print('square-root example rejected by depth test')
    else:
        raise AssertionError('square-root displacements require a different scale')

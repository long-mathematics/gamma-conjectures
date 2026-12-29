"""An exact logarithmic solution tests the square-zero resolvent entry."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

from flint import acb, arb, ctx
from seeds import cis
from rays import decode, encode, execute


def test(exe, path, chain):
    N, r, s, b = 5, 3, 1, 1
    omega = [cis(2*i*arb.pi()/r) for i in range(r)]
    with (path/'model').open('w') as f:
        print(N, r, s, b, 440, 240, *([3, 4] if chain else []), file=f)
        print(2, 2, 1, file=f)
        for v in (omega+[acb(0), acb(0)], omega, [acb(i == 2) for i in range(9)]):
            f.writelines(map(encode, v))
        print(1, 0, file=f)
    points = [acb(1)+acb(i)/32 for i in range(4, 33)]
    with (path/'path0').open('w') as f:
        print(len(points), file=f)
        f.writelines(map(encode, points))
    execute(exe, path, 1)
    with (path/'out0').open() as f:
        vals = [decode(f) for _ in range(N)]
        assert not f.read().strip()
    log2 = acb(2).log()
    expected = [1, 0, 0, 1-2*log2, log2-1 if chain else 0]
    for x, y in zip(vals, expected):
        assert x.overlaps(acb(y)) and x.rad() < arb('1e-65')
    print('logarithmic solution verified, chain', chain)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ctx.prec = 600
    for enabled in (False, True):
        with TemporaryDirectory() as tmp:
            test(Path(sys.argv[1]), Path(tmp), enabled)

"""Alternative compressed transport on the degree residues of a maximal quotient."""
import argparse
import json
from pathlib import Path

from seeds import space, angles, calibration
from flint import ctx
from infinity import infinity
from assemble import extract
from rays import prepare, columns, execute
from reference import sparse


def check(X, folder, exe, bits, order, workers):
    X.sector_angles = lambda: angles(X)
    path = folder/X.name
    path.mkdir(exist_ok=True)
    print(X.name, flush=True)
    prepare(X, path, bits, order)
    execute(exe.resolve(), path, workers)
    finish(X, folder, bits)


def finish(X, folder, bits):
    X.sector_angles = lambda: angles(X)
    path = folder/X.name
    ctx.prec = max(bits, 920)
    G, g = calibration(X, folder)
    X.profile(True)
    Y = columns(X, path)
    v = extract(X, G, g, infinity(X, angles(X)[1]), Y)
    target = folder/(X.name+'.seed')
    if target.exists():
        assert json.loads(target.read_text()) == sparse(v)
        print(X.name, 'seed data agree', flush=True)
    else:
        target.write_text(json.dumps(sparse(v)))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder', type=Path)
    ap.add_argument('exe', type=Path)
    ap.add_argument('bits', type=int)
    ap.add_argument('order', type=int)
    ap.add_argument('workers', type=int)
    ap.add_argument('names', nargs='+')
    args = ap.parse_args()
    for name in args.names:
        check(space(name), args.folder, args.exe, args.bits, args.order, args.workers)

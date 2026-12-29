"""Split a prepared transport by path length with common input enclosures."""
import argparse
from pathlib import Path
import subprocess
import os
import sys

from seeds import space, angles
from fold import parts, finish as finish_pair
from transport import finish
from rays import prepare

# Minimum number of steps, arithmetic precision, Taylor order.
BATCHES = {
    'E7P2': [(108, 2080, 1220), (78, 1650, 975), (0, 1400, 815)],
    'E6P4-plus': [(93, 2060, 1200), (70, 1710, 990), (0, 1470, 855)],
    'E6P4-minus': [(90, 1780, 1050), (64, 1490, 870), (0, 1330, 775)],
}


def batches(X, folder):
    plan = BATCHES[X.name]
    path = folder/X.name
    path.mkdir(exist_ok=True)
    jobs = prepare(X, path, *plan[0][1:])
    assert len(set(jobs)) == len(jobs)
    lines = (path/'model').read_bytes().splitlines(keepends=True)
    settings = list(map(int, lines[0].split()))
    assert jobs == list(map(int, lines[-1].split()[1:]))
    assert sorted(jobs) == list(range(settings[2]))
    def length(i):
        with (path/f'path{i}').open() as f:
            return int(f.readline())
    lengths = {i: length(i) for i in jobs}
    if hasattr(X, 'chain'):
        from rays import decode
        from flint import arb
        from spectrum import setup
        U = setup(X, *X.sector_angles())[0]
        for i in jobs:
            z = U[i]
            with (path/f'path{i}').open() as f:
                for j in range(int(f.readline())):
                    t = decode(f)
                    assert abs((t-z)/z)*(1+1/abs(z)) < arb(3)/8
                    z = t
    for index, (minimum, bits, order) in enumerate(plan):
        used = [i for i in jobs if lengths[i] >= minimum]
        jobs = [i for i in jobs if i not in used]
        if not used:
            continue
        settings[4:6] = [bits, order]
        target = path/f'model-{index}'
        with target.open('wb') as f:
            f.write((' '.join(map(str, settings))+'\n').encode())
            f.writelines(lines[1:-1])
            f.write((' '.join(map(str, [len(used)]+used))+'\n').encode())
        print(X.name, target.name, bits, order, used, flush=True)
        yield target
    assert not jobs


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder', type=Path)
    ap.add_argument('name', choices=('E64', 'E72'))
    ap.add_argument('--exe', type=Path)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--finish', action='store_true')
    args = ap.parse_args()
    X = space(args.name)
    X.sector_angles = lambda: angles(X)
    groups = parts(X) if args.name == 'E64' else [X]
    if args.finish:
        precision = max(BATCHES[Y.name][0][1] for Y in groups)
        if len(groups) == 2:
            finish_pair(X, args.folder, *groups, bits=precision)
        else:
            finish(X, args.folder, precision)
        sys.exit(0)
    for Y in groups:
        for model in batches(Y, args.folder):
            if args.exe:
                path = model.parent
                subprocess.run([str(args.exe.resolve()), str(model), str(path/'path'),
                                str(path/'out')], check=True,
                               env=dict(os.environ, OMP_NUM_THREADS=str(args.workers)))

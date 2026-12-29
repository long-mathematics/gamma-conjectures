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
    'D8P3-plus': [(95, 2000, 1170), (74, 1740, 1015), (0, 1450, 855)],
    'D8P3-minus': [(0, 1370, 810)],
    'B8P3': [(112, 2360, 1380), (85, 1960, 1140), (65, 1650, 965), (0, 1440, 845)],
    'D9P3-plus': [(112, 2420, 1420), (85, 2010, 1170), (65, 1710, 1000), (0, 1490, 870)],
    'D9P3-minus': [(0, 1440, 850)],
    'B9P3': [(126, 2530, 1480), (91, 2160, 1260), (67, 1800, 1050), (0, 1500, 890)],
    'C9P3': [(126, 2550, 1490), (92, 2180, 1270), (67, 1770, 1040), (0, 1480, 860)],
    'C8P7': [(146, 2720, 1590), (113, 2400, 1410), (84, 2070, 1220), (63, 1730, 1010), (0, 1510, 895)],
    'C8P3': [(100, 2160, 1260), (77, 1780, 1040), (0, 1500, 880)],
    'B7P4': [(126, 2580, 1500), (89, 2090, 1230), (67, 1690, 990), (0, 1430, 835)],
    'B7P5': [(126, 2580, 1500), (89, 2090, 1230), (67, 1690, 990), (0, 1430, 835)],
    'B7P6': [(103, 2170, 1270), (74, 1770, 1040), (0, 1460, 855)],
    'D7P4-plus': [(105, 2200, 1290), (76, 1810, 1060), (0, 1460, 855)],
    'D7P4-minus': [(105, 2200, 1290), (76, 1810, 1060), (0, 1460, 855)],
    'D7P5-plus': [(98, 2170, 1270), (72, 1760, 1040), (0, 1450, 850)],
    'D7P5-minus': [(98, 2170, 1270), (72, 1760, 1040), (0, 1450, 850)],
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
    ap.add_argument('name', choices=('E64', 'E72', 'B74', 'B75', 'B76', 'D74', 'D75', 'C83', 'D83', 'D93', 'B83', 'B93', 'C93', 'C87'))
    ap.add_argument('--exe', type=Path)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--finish', action='store_true')
    args = ap.parse_args()
    X = space(args.name)
    X.sector_angles = lambda: angles(X)
    groups = parts(X) if args.name in ('E64', 'D74', 'D75', 'D83', 'D93') else [X]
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

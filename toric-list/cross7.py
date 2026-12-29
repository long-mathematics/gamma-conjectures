"""Recompute all twelve reducible classes and a control in a spectral basis."""
import argparse
import json
from pathlib import Path

from dual import solve
from gauge import Quantum
from sevenfold import source
from support import character


def crosscheck(at, data, selected):
    target = {j: groups for j, groups, *_ in data
              if j == 647 or any(len(a) > 1 for a in groups)}
    assert 647 in target and len(target) == 13
    assert not selected or set(selected) <= target.keys()
    high = {2641: 2480, 1487: 2480, 2648: 2790, 1488: 2790,
            1480: 3600, 1486: 3600, 1640: 4300}
    for j in selected or sorted(target):
        q = Quantum(at(j)).gauge()
        prec = high.get(j, 780)
        order, endpoint = (prec*4//5, 360) if j in high else (300, 240)
        a = solve(q, prec, order, endpoint)
        v = character(q, target[j])
        assert a == v or a == [-x for x in v]
        print(j, 'rank', q.n, 'precision', prec, 'agrees', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    parser = argparse.ArgumentParser()
    parser.add_argument('input', type=Path)
    parser.add_argument('selected', nargs='*', type=int)
    args = parser.parse_args()
    rows = json.loads(Path(__file__).with_name('dual7.json').read_text())
    crosscheck(source(args.input), rows, args.selected)

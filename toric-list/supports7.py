"""Audit coverage, exceptional supports and logs in the sevenfold computation."""
import argparse
from collections import Counter
import json
from pathlib import Path

from sevenfold import read_witnesses


HERE = Path(__file__).resolve().parent


def rows(data, where):
    result = json.loads(data.read_text())
    ids = [r[0] for r in result]
    assert ids == sorted(set(ids))
    if where is None:
        return result, None
    output = [line.split() for line in where.read_text().splitlines()]
    assert [int(r[0]) for r in output] == ids
    return result, dict(zip(ids, output))


def report(wall_log, dual_log):
    cases = read_witnesses(HERE/'sevenfold.csv')
    needed = {j for j, (_, _, code, _) in cases.items() if code in ('O-', 'R-')}
    found = set()
    for mode, logfile in [('wall', wall_log), ('dual', dual_log)]:
        data, results = rows(HERE/(mode+'7.json'), logfile)
        sizes = []
        summary = Counter()
        for j, support, *other in data:
            assert j in needed and j not in found
            found.add(j)
            n, _, code, weights = cases[j]
            sizes.append(n)
            if mode == 'wall':
                groups = [[i] for i in support]
            else:
                groups = support
            typ = tuple(sorted(map(len, groups)))
            summary[code, typ] += 1
            if results is not None:
                record = results[j]
                labels = ['+'.join(map(str, g)) for g in groups]
                header = [str(j), code, 'rank', str(n),
                          'face' if mode == 'wall' else 'equations', *labels, 'half']
                assert record[:len(header)] == header
                half = record[len(header):len(header)+len(weights)]
                assert len(list(map(int, half))) == len(weights)
                tail = record[len(header)+len(weights):]
                if mode == 'dual':
                    assert tail[::2] == ['steps', 'isolated']
                    assert int(tail[1]) > 0 and int(tail[3]) == n
                else:
                    assert tail[::2] == ['cells', 'interior', 'depth']
                    assert 0 < int(tail[3]) <= int(tail[1]) and int(tail[5]) >= 0
        print(mode, len(data), 'sum of ranks', sum(sizes), 'maximum rank', max(sizes))
        for (code, typ), count in sorted(summary.items()):
            print(' ', code, 'group sizes', *typ, 'count', count)
    assert found == needed and len(found) == 3816
    print('covered', len(found), 'missing', len(needed-found))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Enable assertions.")
    ap = argparse.ArgumentParser()
    ap.add_argument('--logs', type=Path, nargs=2,
                    default=[HERE/'wall7.log', HERE/'dual7.log'])
    ap.add_argument('--data-only', action='store_true')
    args = ap.parse_args()
    report(*([None, None] if args.data_only else args.logs))

"""Replay reference matrices without any Demazure weight tables."""
import contextlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from schubert import compute, space
from sector_checks import CASES

HERE = Path(__file__).parent


def check(name, path, folder):
    X = space(name.replace('P', ''))
    assert X.name == name
    with contextlib.redirect_stdout(io.StringIO()):
        compute(X, folder)
    ref = json.loads((folder/(name+'.ref')).read_text())
    stored = json.loads((path/(name+'.json')).read_text())
    keys = [k for k in ('euler', 'twist', 'moments') if k in stored]
    assert len(keys) == (3 if path == HERE else 2)
    for k in keys:
        assert ref[k] == stored[k]
    print(name, 'rank', X.hdim, 'verified', *keys)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for name in ('E6P1', 'E6P6', 'E7P7'):
            check(name, HERE, folder)
        for name in sorted(CASES):
            check(name, HERE/'sectors', folder)

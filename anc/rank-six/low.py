"""Three low-rank direct checks at phase 123/1000 radians.

Run 'python low.py' from this directory. No interval data are loaded.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import flags45 as f

CASES = {
    (2, 2): (1, 1, [3]),
    (3, 2): (2, 5, [5, 4, 6, 11, 10, 9, 8, 10, 9, 10]),
    (3, 3): (0, 4, [7, 6]),
}


def main():
    expected = json.loads((HERE / "small.json").read_text())
    for (n, k), (m, cut, word) in CASES.items():
        f.cases[n, k] = (123, 1000, m)
        out = f.run(n, k, workers=1)
        assert out["mutations"] == word
        assert f.N in (4, 8, 12) and f.F <= 7
        assert sum((u / f.d).imag > 0 for u in f.U[: f.N - m]) == cut
        assert json.loads(json.dumps(out)) == expected[f"{n}{k}"]
        print(f"IG({k},{2 * n}) verified", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()

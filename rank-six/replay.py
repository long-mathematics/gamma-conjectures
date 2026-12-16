"""Check rank-six integer comparisons, taking G, L and the seeds as inputs."""
import json
import sys
from pathlib import Path
from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "anc"))
import flags45 as f


def check(k, n, m, first, cut, length):
    data = json.loads((HERE / f"ig{k}.json").read_text())
    r = 13 - k
    assert (data["k"], data["first_twist"], data["cut"]) == (k, first, cut)

    def read(key, size):
        columns = data[key]
        assert len(columns) == size
        a = f.S.zeros(n, size)
        for j, column in enumerate(columns):
            for row, entry in column.items():
                i = int(row)
                assert 1 <= i <= n and str(i) == row
                assert type(entry) is int and entry != 0
                a[i - 1, j] = entry
        return a

    g = read("euler", n)
    twist = read("twist", n)
    seed = read("seed", (n - m) // r)
    center = read("center", m)
    assert g.is_upper and all(x == 1 for x in g.diagonal())
    assert twist.T * g * twist == g
    block = seed
    inverse = twist.inv()
    assert all(x.is_Integer for x in inverse)
    for _ in range(-first):
        block = inverse * block
    blocks = [block]
    for _ in range(1, r):
        blocks.append(twist * blocks[-1])
    exterior = f.S.Matrix.hstack(*blocks)
    assert exterior.shape == (n, n - m)
    target = exterior[:, :cut].row_join(center).row_join(exterior[:, cut:])
    gram = target.T * g * target
    assert gram.is_upper and all(x == 1 for x in gram.diagonal())
    assert abs(fmpz_mat(f.intlist(target)).det()) == 1
    word = data["word"]
    assert len(word) == length and all(type(x) is int and 1 <= abs(x) < n for x in word)
    result = f.replay(g, f.S.eye(n), word)
    for j in range(n):
        assert result[:, j] in (target[:, j], -target[:, j])
    print(f"IG({k},12)  seeds {seed.cols}  exterior {n-m}  central {m}  "
          f"moves {length}  matched {n}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O or -OO")
    check(2, 60, 5, -5, 47, 748)
    check(3, 160, 0, -4, 160, 5125)

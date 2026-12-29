"""Compare recomputed integer inputs with a certificate and test the Gamma pairing."""
import json
from pathlib import Path
import sys

from flint import acb, acb_mat, arb, ctx

from geometry import Space
from assemble import load, restore
from infinity import power_sum
from spectrum import cis


def check(folder, k):
    X = Space(7, k)
    n = X.hdim
    P, m = X.profile(full=True)
    assert m == n - sum(a.rank() for a in X.Ar)
    assert P.gcd(P.derivative()).degree() == 0
    record = json.loads(Path(__file__).with_name(f"ig{k}.json").read_text())
    ref = json.loads((folder / f"ref7-{k}.json").read_text())
    for key in ("euler", "twist"):
        assert ref[key] == record[key]
    assert json.loads((folder / f"seed7-{k}.json").read_text()) == record["seed"]
    G, L, _ = restore(X, folder)
    ctx.prec = 920
    g = load(X, folder / f"g7-{k}.arb")
    # At positions (i,j) only the power h[i]-h[j] of R can contribute.
    sums = power_sum(X)
    pi = arb.pi()

    def translated(z):
        coefs = [acb(1)]
        for i in range(1, X.dim+1):
            coefs.append(coefs[-1] * z / i)
        return acb_mat([[sums[i,j] * coefs[d-e] if d >= e else 0
                         for j, e in enumerate(X.h)] for i, d in enumerate(X.h)])

    assert (translated(acb(0, 2*pi/X.r)) * g).overlaps(g * acb_mat(L))
    half = translated(acb(0, -pi)) * g
    grades = [cis(pi * (2*d-X.dim) / 2) for d in X.h]
    rows = half.tolist()
    left = acb_mat([[a*grades[i] for a in rows[i]] for i in X.dual])
    pair = left.transpose() * g
    assert all(a.contains(t) and abs(a-t) < arb("1e-40")
               for a, t in zip(pair.entries(), G.entries()))
    print(f"IG({k},14)  simple exterior {X.r*P.degree()}  nullity {m}  "
          "Euler, twist, half-turn and seed data agree")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for arg in sys.argv[2:]:
        check(Path(sys.argv[1]), int(arg))

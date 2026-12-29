"""Calibrated sector columns on a maximal quotient with simple exterior values."""
import json
from pathlib import Path
import sys

from flint import acb, acb_mat, arb, ctx
from basis import space, evaluation
from reference import frame, sparse, status
from assemble import matrix, isolate
from spectrum import setup, unpack, cis
from infinity import infinity, power_sum
import flags45 as f


def angles(X=None):
    values = {'E8P8': 5752, 'E7P2': 16883, 'E6P4': 8442,
              'B7P7': 16814, 'B8P8': 16677, 'B7P3': 11608, 'D7P3': 27226,
              'B7P4': 26952, 'B7P5': 21198, 'B7P6': 12156,
              'D7P4': 22979, 'D7P5': 19828, 'C8P3': 10238,
              'D8P3': 9690, 'B8P3': 13526, 'D9P3': 13389, 'B9P3': 7498,
              'C9P3': 19006, 'C8P7': 30377}
    if X is not None and X.name in values:
        phase = arb(values[X.name])/100000
        return phase, phase
    return arb(11)/100, arb(13)/100


def restore(X, folder):
    data = json.loads((folder/(X.name+'.ref')).read_text())
    return [matrix(X.hdim, data[k]) for k in ('euler', 'twist', 'moments')]


def calibration(X, folder):
    G, L, rep = restore(X, folder)
    E, D, den = evaluation(X)
    g = frame(X, E, D, den, rep)
    sums = power_sum(X)
    pi = arb.pi()

    def translate(z):
        c = [acb(1)]
        for j in range(1, X.dim+1):
            c.append(c[-1]*z/j)
        return acb_mat([[sums[i, j]*c[a-b] if a >= b else 0
                         for j, b in enumerate(X.h)] for i, a in enumerate(X.h)])

    assert (translate(acb(0, 2*pi/X.r))*g).overlaps(g*acb_mat(L))
    half = (translate(acb(0, -pi))*g).tolist()
    grades = [cis(pi*(2*d-X.dim)/2) for d in X.h]
    left = acb_mat([[a*grades[i] for a in half[i]] for i in X.dual])
    assert isolate(left.transpose()*g, arb('1e-40')) == G
    return G, g


def seeds(X, folder, bits=800, order=400):
    ctx.prec = bits
    N = X.hdim
    f.N, f.b0 = N, (X.dim+1)//2
    G, g = calibration(X, folder)
    P, m = X.profile(True)
    s = P.degree()
    assert m == N-sum(a.rank() for a in X.Ar)
    assert s == min(map(len, X.blocks))
    center, phase = angles(X)
    U, S, B, omega, gap = setup(X, center, phase)
    assert all(abs(u)<50 for u in U)
    V, M = unpack(X, S, B, omega, True)
    assert (acb_mat(X.A)*V).overlaps(V*f.diag(U))
    C = V.solve(f.diag([d-arb(X.dim)/2 for d in X.h])*V)
    assert C.overlaps(M)
    for i in range(X.r*s):
        assert C[i, i].contains(0)
        C[i, i] = 0
    bound = max(sum(abs(z) for z in row) for row in C.tolist())
    assert order > f.b0 and arb('0.37')*(1+bound/order) < arb('0.5')
    status(X.name, 'orbits', s, 'zero', m, 'gap', float(gap), 'norm', float(bound))
    p = infinity(X, phase)
    endpoint = 384*cis(phase)
    pairing = acb_mat(G.inv(integer=True))*(p*g).transpose()
    out = []
    for i in range(s):
        v, count = f.propagate(i, U, C, cis(phase)*3/2, order)
        Y = V*v
        Z = Y*endpoint-acb_mat(X.A)*Y
        right = acb_mat([[Z[j, 0]] for j in X.dual])
        values = pairing*right
        err = max(z.rad() for z in values.entries())
        status(X.name, 'seed', i, 'steps', count, 'log2 radius', float(err.log()/arb(2).log()))
        row = list(map(int, isolate(values).entries()))
        if next(x for x in row if x) < 0:
            row = [-x for x in row]
        out.append(row)
    from flint import fmpz_mat
    seed = fmpz_mat(out).transpose()
    E = seed.transpose()*G*seed
    assert E.is_upper_triangular() and all(E[i, i] == 1 for i in range(s))
    (folder/(X.name+'.seed')).write_text(json.dumps(sparse(seed)))
    status(X.name, 'nonzeros', sum(map(len, sparse(seed))))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    for name in sys.argv[2:]:
        seeds(space(name), Path(sys.argv[1]))

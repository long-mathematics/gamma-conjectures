"""D5 with both spin nodes omitted. Compare scalar coefficients and matrix saddle.

All spectral/limit comparisons here are numerical diagnostics.
"""
from math import exp, fsum, lgamma, log, pi, sqrt
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"homogeneous"))
from rootdata import cartan, dot, positive, sub


def operators():
    C = cartan("D", 5)
    cols = list(zip(*C))

    def reflect(x, i):
        return sub(x, x[i], cols[i])

    def action(path, x):
        for i in reversed(path):
            x = reflect(x, i)
        return x

    origin = (0, 0, 0, 1, 1)
    paths = {origin: ()}
    states = [origin]
    for x in states:
        for i, c in enumerate(x):
            if c > 0:
                y = reflect(x, i)
                if y not in paths:
                    paths[y] = (i,) + paths[x]
                    states.append(y)
    assert len(paths) == 80 and len(paths[states[-1]]) == 14
    index = dict(zip(states, range(80)))
    deg = [len(paths[x]) for x in states]
    terms = {}
    for root, dual in positive(C):
        r = tuple(dot(v, root) for v in C)
        a, b = dual[-2:]
        if not a+b:
            continue
        for j, x in enumerate(states):
            i = index[sub(x, a+b, action(paths[x], r))]
            if deg[i] == deg[j]+1:
                weight = (0, 0)
            elif deg[i] == deg[j]+1-5*(a+b):
                weight = (a, b)
            else:
                continue
            terms.setdefault(weight, np.zeros((2, 80, 80), dtype=int))[:, i, j] += [a, b]
    for q in ((1, 1), (2, 3), (5, 2)):
        M, N = sum(u*q[0]**a*q[1]**b for (a, b), u in terms.items())
        assert np.array_equal(M@N, N@M)
    assert all(a in (0, 1) and b in (0, 1) for a, b in terms)
    return terms


def period(ops, size):
    # Iterating by d+e, solve the classical nilpotent part by back substitution.
    # Rows are scaled by (d! e!)^5 / 8^(d+e) before storage.
    data = np.zeros((size, size, 80))
    data[0, 0, 0] = 1
    A = {w: 5*M.sum(axis=0) for w, M in ops.items()}
    classical = A.pop((0, 0))
    assert np.count_nonzero(np.triu(classical)) == 0
    A = [(a, b, *np.nonzero(B), B[np.nonzero(B)]) for (a, b), B in A.items()]
    arrows = [np.nonzero(classical[:, i])[0] for i in range(80)]
    for k in range(1, 2*size-1):
        d = np.arange(max(0, k-size+1), min(size, k+1))
        e = k-d
        rhs = np.zeros((len(d), 80))
        for a, b, row, col, wt in A:
            valid = np.where((d >= a) & (e >= b))[0]
            v = d[valid]
            w = e[valid]
            ratio = (v*1.0)**(5*a)*(w*1.0)**(5*b)/8**(a+b)
            prev = data[v-a, w-b]
            for i, j, u in zip(row, col, wt):
                rhs[valid, j] += prev[:, i]*u*ratio
        for j in range(79, -1, -1):
            for i in arrows[j]:
                rhs[:, j] += rhs[:, i]*classical[i, j]
            rhs[:, j] /= 5*k
        data[d, e] = rhs
    p = data[:, :, 0]
    assert np.all(np.isfinite(p)) and np.all(p > 0)
    assert np.allclose(p, p.T) and np.allclose(p[:, 0]*8.**np.arange(size), 1)
    return p


def spectral(ops, q):
    M = sum(B*q[0]**a*q[1]**b for (a, b), B in ops.items())
    A = 5*M.sum(axis=0)
    values, right = np.linalg.eig(A)
    k = np.argmax(values.real)
    E = values[k].real
    v = right[:, k].real
    vals2, left = np.linalg.eig(A.T)
    w = left[:, np.argmax(vals2.real)].real
    w = w/(w@v)
    assert np.all(v/v[0] > 0) and np.all(w/w[0] > 0)
    g = v[-1]*w[0]
    assert g > 0
    p = w@M@v
    K = np.zeros((2, 2))
    for (a, b), B in ops.items():
        K += np.outer(w@B@v, (a, b))*q[0]**a*q[1]**b
    assert np.all(K >= 0) and np.allclose(K, K.T)
    assert np.allclose(5*K.sum(axis=1), p)
    assert abs(5*sum(p)-E) < 1e-10
    return E, p, K, sqrt(g/(2*pi)**14)


def compare(coef, spec, q0, rows):
    # Choose the section parameters making q0 the ambient weight at the saddle.
    E, p, K, C = spec
    D = np.array(rows)
    h = D@p
    q = np.array(q0)*np.exp(-D.T@np.log(h))
    residual = 5-D.sum(axis=0)
    shift = fsum(q[i]*exp(sum(lgamma(1+r[i]) for r in rows))
                 for i in range(2) if residual[i] == 1)
    F = E-sum(h)
    T = F-shift
    neg = (np.diag(h)-D@K@D.T)/np.outer(h, h)
    assert min(np.linalg.eigvalsh(neg)) > 0 and T > 0
    C *= (2*pi)**(len(rows)/2)/sqrt(np.linalg.det(neg))
    power = (14-len(rows))/2
    size = len(coef)
    f = np.array([lgamma(i+1) for i in range(9*size)])
    a, b = np.indices(coef.shape)
    terms = np.log(coef)+(a+b)*log(8)-5*(f[a]+f[b])+a*log(q[0])+b*log(q[1])
    for i, j in rows:
        terms += f[i*a+j*b]
    deg = a*residual[0]+b*residual[1]
    ratios = []
    times = (20, 30, 40, 50, 60)
    for t in times:
        vals = np.exp(terms+deg*log(t)-F*t+power*log(t)-log(C))
        total = vals.sum()
        assert vals[-1].sum()+vals[:, -1].sum() < 1e-6
        ratios.append(total)
    estimate = np.polynomial.polynomial.polyfit(1./np.array(times), ratios, 4)[0]
    assert abs(estimate-1) < 0.0001
    assert abs(ratios[-1]-1) < 0.1
    assert abs(ratios[-1]-1) < abs(ratios[0]-1)
    print(f"ambient {q0} rows {rows} T {T:.7f} ratios",
          " ".join(f"{r:.7f}" for r in ratios), f"extrapolated {estimate:.6f}")


ops = operators()
coef = period(ops, 260)
for q0 in [(1, 1), (4, 1)]:
    spec = spectral(ops, q0)
    for rows in [[(4, 0)], [(4, 0), (0, 4)], [(2, 1), (1, 2)], [(1, 3), (3, 0)]]:
        compare(coef, spec, q0, rows)

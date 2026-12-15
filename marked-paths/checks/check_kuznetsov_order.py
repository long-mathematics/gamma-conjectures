"""Check the proposed triangular order by the Euler form in each rank.

Requires check_windings.py. Run python check_kuznetsov_order.py 2 3 4 5 6 7 8.
"""

import argparse
from sympy import Matrix
from check_windings import fixed_basis, gram, line_chi, raw


def kuz_order(pair):
    a, b = pair
    if a+b > 0 or (a, b) == (0, 0):
        return 0, b, -a
    return 1, -a, -b


def test(n):
    # Full Kuznetsov collection, twisted so that the first block starts
    # at 1-n. The label (a,b) means Sym^(b-a) U^vee(a).
    labels = [(a, a+d) for a in range(1-n, n)
              for d in range(n if a < 0 else n-1)]
    G = gram(n)
    T = Matrix([[sum(line_chi(n, i-u, a+b-i-v) for i in range(a, b+1))
                  for a, b in labels] for u, v in raw(n)])
    E = G.inv()*T
    assert all(v.is_Integer for v in E)
    H = E.T*G*E
    assert H.is_upper and all(v == 1 for v in H.diagonal())
    _, K = fixed_basis(n, 0)
    V = H.inv()*E.T*G*K
    assert E*V == K
    # Unique left-orthogonal normalization of the q-intersection flag.
    C = V.T*H*V
    for i in range(V.cols):
        assert C[i, i] == 1
        coefficients = C[i+1:, i]
        V[:, i+1:] -= V[:, i]*coefficients.T
        C[i+1:, i+1:] -= coefficients*C[i, i+1:]
    normalized = V.T*H*V
    assert normalized.is_upper and all(v == 1 for v in normalized.diagonal())
    order = sorted(range(V.rows), key=lambda i: kuz_order(labels[i]))
    pivots = [next(i for i in reversed(order) if V[i, j]) for j in range(V.cols)]
    assert sorted(pivots) == list(range(V.rows))
    assert all(abs(V[i, j]) == 1 for j, i in enumerate(pivots))
    print(f"C{n}  {V.cols} distinct unit pivots", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ranks", nargs="*", default=[2, 3, 4], type=int)
    for rank in parser.parse_args().ranks:
        test(rank)

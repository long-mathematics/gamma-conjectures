"""Middle prefixes of IG(2,2n) on the negative sigma_2 slice.

The twist a means Sym^(n-1) U^*(a) modulo the positive exterior span.
The edge is in the cyclic labelling of the residual A lattice.
"""

from argparse import ArgumentParser


def chain(n):
    if n < 3:
        raise ValueError("the central scan requires n >= 3")
    ell = n - 1
    # Order by |theta-pi+2*pi*j/ell| for infinitesimal positive theta.
    for j in sorted(range(ell), key=lambda j: (abs(2 * j - ell), j)):
        # For the last edge (n,1), use the complementary edge (1,2)
        # so the resulting list permutes the original residual collection.
        yield j, n - j, 1 + (n - j) % n, -j if j else 1 - n


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rank", type=int)
    n = parser.parse_args().rank
    print("critical-index vertex1 vertex2 twist")
    for row in chain(n):
        print(*row)

"""Independent integral checks of the nested symplectic endpoint obstructions.

Python 3.10+ and SymPy. Run with assertions enabled.
Line weights (a,b) denote x^a d^b. Weyl's formula evaluates the pairing.
The shifted examples use left Euler orthogonality against x times
symmetric Laurent polynomials. The principal examples use coordinates
in the ambient semiorthonormal basis.
"""
from functools import cache
from itertools import combinations
from math import gcd, prod
import sympy as S


@cache
def line_chi(n, a, b):
    # Weyl dimension formula for weight (a,b,0,...,0) of Sp_{2n}.
    rho = list(range(n, 0, -1))
    def weyl(c):
        return prod(c) * prod(x*x-y*y for x, y in combinations(c, 2))
    v = [n+a, n-1+b] + rho[2:]
    q, r = divmod(weyl(v), weyl(rho))
    assert r == 0
    return q


def plane_discriminant(M, G):
    # Compute the determinant on the saturation using the gcd of all minors.
    A = M.nullspace()
    assert len(A) == 2
    K = S.Matrix.hstack(*(v*S.ilcm(*(x.q for x in v)) for v in A))
    assert M*K == S.zeros(M.rows, 2)
    index = gcd(*(int(K[i, 0]*K[j, 1]-K[i, 1]*K[j, 0])
                  for i, j in combinations(range(K.rows), 2)))
    return (K.T*G*K).det() / index**2


def check(n, m):
    N = 2*n
    if n == 2:
        assert m not in (-1, 0)
        idx = [0, 1, -1, 2]
        raw = [(m+i, 0) for i in idx] + [(m+i, 1) for i in idx[:2]]
        target = S.Rational((m*(m+1)-5)**2+27, 4*gcd(m-1, 3)**2)
    else:
        assert n >= 3 and m >= n+1
        raw = ([(m+i, 0) for i in range(1-n, n+1)]
               + [(m+i, 1) for i in range(1-n, n)])
        target = S.Rational((N-1)**2-(N-2)*(m-n)*(m+n-1), gcd(m-n, N-1)**2)

    def pair(x, y):
        return line_chi(n, y[0]-x[0], y[1]-x[1])

    G = S.Matrix([[pair(x, y) for y in raw] for x in raw])
    assert G.det() == 1
    # Each rank-two symmetric polynomial descends. Fill enough test rows
    # to cut out a plane. Two independent pullbacks in the proof give
    # the opposite inequality on dimension.
    M = S.Matrix([[pair((1+i, j), v)+pair((1+j, i), v) for v in raw]
                  for i in range(N+1) for j in range(i+1)])
    assert plane_discriminant(M, G) == target
    return int(target)


def check_principal():
    # At angle pi/2+epsilon/2 the normalized positive-angle columns
    # have the indicated order. The shift by one clockwise turn
    # tensors by x^-4 d^-2. Compute all coordinates by Euler duality.
    initial = [(i,j) for j in [0,1] for i in [0,1,-1,2]]
    def pair(u,v):
        return line_chi(2,v[0]-u[0],v[1]-u[1])
    G = S.Matrix([[pair(u,v) for v in initial] for u in initial])
    F = S.Matrix([[pair(u,(i+4,2)) for i in range(4)] for u in initial])
    Q = S.eye(8)
    for i in range(8):
        for j in range(i):
            Q[:,i] -= Q[:,j]*(Q[:,i].T*G*Q[:,j])[0]
    assert (Q.T*G*Q).is_upper and (Q.T*G*Q).det()==1
    order = [6,2,8,5,4,1,7,3]
    U = (G*Q[:,[j-1 for j in order]]).inv()*F
    H = S.Matrix(4,4,lambda i,j: pair((i,0),(j,0)))
    assert plane_discriminant(U[6:,:],H)==-4
    print("Sp4 with principal logarithms, determinant -4.")


def check_principal_family(n):
    # Test the projected prefix without assuming the hyperplane description.
    N = 2*n
    r = N-2
    def order(s):
        return [0]+[j for l in range(1,s//2+1) for j in (l,-l) if j>-s//2]
    raw = [(i,j) for j in order(r) for i in order(N)]
    def pair(u,v):
        return line_chi(n,v[0]-u[0],v[1]-u[1])
    G = S.Matrix([[pair(u,v) for v in raw] for u in raw])
    F = S.Matrix([[pair(u,(i+N,r)) for i in range(N)] for u in raw])
    Q = S.eye(len(raw))
    H = G.copy()
    for i in range(len(raw)):
        assert H[i,i]==1
        Q[:,i+1:] -= Q[:,i]*H[i+1:,i].T
        H[i+1:,i:] -= H[i+1:,i]*H[i,i:]
    assert (Q.T*G*Q).is_upper
    omit = [raw.index((-1,0)),raw.index((-1,1 if r==2 else -1))]
    M = ((G*Q).inv()*F)[omit,:]
    assert M.rank()==2
    # The columns of K span a saturated lattice by direct summand
    # decomposition in the basis 1,x,...,x^(N-1) twisted by x^-N.
    K = S.Matrix(N,N-1,lambda i,j: S.binomial(j-N,i))
    K = S.Matrix(N,N,lambda i,j:S.binomial(j,i)).inv()*K
    K[:,0] += K[:,-1]
    K = K[:,:-1]
    assert M*K == S.zeros(2,N-2)
    A = S.Matrix(N,N,lambda i,j: pair((i,0),(j,0)))
    det = (K.T*A*K).det()
    assert det==2-N*(N-1)//2
    return det


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for m in range(-30, 31):
        if m not in (-1, 0):
            check(2, m)
    print("Sp4, 59 lifts checked. At m=2 the determinant is", check(2, 2))
    for n in range(3, 9):
        for m in range(n+1, n+8):
            check(n, m)
        assert check(n, n+2) == 5-4*n*n
        print(f"Sp{2*n}, seven lifts checked. At m={n+2} the determinant is {5-4*n*n}.")
    check_principal()
    for n in range(2,6):
        print(f"Sp{2*n} principal family, determinant {check_principal_family(n)}.")

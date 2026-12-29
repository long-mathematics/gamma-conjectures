"""Check the two-plane Seidel character at q=1 against Chevalley multiplication."""
from pathlib import Path
import sys
from flint import fmpz_mat

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'homogeneous'))
from rootdata import Quotient


def signed_indices(w):
    """Convert fundamental coordinates to the two signed orthonormal indices."""
    x = w[:-1]+(w[-1]//2,)
    assert w[-1]%2==0
    v = tuple(sum(x[i:]) for i in range(len(x)))
    assert sum(abs(a) for a in v)==2 and max(map(abs,v))==1
    return tuple((i+1)*a for i,a in enumerate(v) if a)


def spin_test(n):
    X = Quotient('B',n,2)
    m,r = X.hdim,X.r
    labels = list(map(signed_indices,X.W))
    order = [*range(2,n+1),*range(-n,-1)]
    assert len(set(labels))==m and r==len(order)==2*n-2
    S = fmpz_mat(m,m)
    I = fmpz_mat(m,m)
    for i,(a,b) in enumerate(labels):
        j = labels.index((-a if abs(a)==1 else a,b))
        S[j,i] = I[i,i] = 1
    assert S*S==I and S*X.A==X.A*S
    assert (I-S).rank()==r
    assert all(x%r==0 for x in X.A.entries())
    H = X.A/r
    M = fmpz_mat(m,r)
    B = fmpz_mat(r,r)
    for i,k in enumerate(order):
        j = labels.index((1,k))
        l = labels.index((-1,k))
        assert X.h[j]==i and X.h[l]==i+r
        M[j,i],M[l,i] = 1,-1
        B[(i+1)%r,i] = 2 if k==n else -2 if k==-2 else 1
    assert S*M==-M and M.rank()==r and H*M==M*B
    assert list(B.charpoly())==[4]+[0]*(r-1)+[1]
    C = H**r+4*I
    assert C*M==fmpz_mat(m,r) and C.rank()==m-r
    print('B',n,'rank',m,'plus',m-r,'minus',r,'equals kernel H^r+4',flush=True)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    for n in range(3,13):
        spin_test(n)

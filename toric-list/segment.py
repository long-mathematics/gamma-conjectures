"""Interpolation of the toric Euler characteristic polynomial along a nef segment."""
from functools import cache
from math import comb, factorial, prod
from subprocess import check_output

from flint import fmpq, fmpz_mat, fmpz_poly
from boundary import lifts


@cache
def interpolation(m):
    differences=fmpz_mat(m+1,m+1)
    changes=fmpz_mat(m+1,m+1)
    fac=factorial(m)
    p=fmpz_poly([1])
    for k in range(m+1):
        q=fac//factorial(k)
        for i in range(k+1):
            changes[i,k]=q*p[i]
            differences[k,i]=comb(k,i)*(-1)**(k-i)
        p=p*fmpz_poly([-k,1])
    return changes*differences,fac

def exact(A,m):
    vals=[]
    for i in range(m+1):
        P=A[-1]
        for Q in A[-2::-1]:
            P=P*i+Q
        vals.append(P.charpoly().coeffs())
    T,d=interpolation(m)
    Y=(T*fmpz_mat(vals)).transpose()
    out=[]
    for row in Y.tolist():
        assert all(v%d==0 for v in row)
        out.append(fmpz_poly([v//d for v in row]))
    return out

def fastcurve(A,m,exe):
    n=A[0].nrows()
    def bound(layers):
        return prod(1+sum(abs(int(x)) for row in group for x in row)
                    for group in zip(*(a.tolist() for a in layers)))
    bits=min(bound(A),bound([a.transpose() for a in A])).bit_length()
    txt=' '.join(map(str,[n,len(A),m,bits]))+'\n'
    txt+='\n'.join(' '.join(map(str,a.entries())) for a in A)
    raw=check_output([str(exe.resolve())],input=txt.encode())
    P=[fmpz_poly(list(map(int,line.split()))) for line in raw.splitlines()]
    assert len(P)==n+1 and P[n]==1
    return P


def segment(X,V,exe=None, *, max_slope=1):
    slope=max(fmpq(a,d) for col in lifts(X,V) for a,d,row in col)
    assert 0<slope<=max_slope
    m=int(slope*X.n)
    A=X.matrix(boundary=V,symbolic=True,slope=slope)
    assert A==X.matrix(boundary=V,symbolic=True,reverse=True,slope=slope)
    out=exact(A,m) if exe is None else fastcurve(A,m,exe)
    assert len(out)==X.n+1 and out[-1]==1
    assert all(f.degree()<=int((X.n-i)*slope) for i,f in enumerate(out))
    assert fmpz_poly([f(0) for f in out])==A[0].charpoly()
    for u in (1,-1):
        B=A[-1]
        for T in A[-2::-1]:
            B=B*u+T
        assert B.charpoly()==fmpz_poly([f(u) for f in out])
    assert X.polynomial(cross=True)==(fmpz_poly([f(1) for f in out]),1)
    return out

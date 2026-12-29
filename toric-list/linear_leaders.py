"""Certify the five failures at linear order using exact FLINT interpolation."""
from pathlib import Path
import sys

from flint import ctx, fmpz_poly

from collision import Fan, minimum, read, roots, segment, supports


def box(a,lo):
    return (10**6)*a>lo and (10**6)*a<lo+1


def check(X,i,j):
    assert tuple(-a for a in X.B[i])==tuple(X.B[j]) and supports(X,i,j)
    V=[int(t not in (i,j)) for t in range(X.m)]
    P=segment(X,V,None,max_slope=16)
    T=fmpz_poly([2,1])
    R=[fmpz_poly([p[r] for p in P])(T) for r in range(max(p.degree() for p in P)+1)]
    L=min(k for k in range(X.n+1) if R[0][k])
    assert L>0 and all(r+k>=L for r,t in enumerate(R) for k,x in enumerate(t.coeffs()) if x)
    A=fmpz_poly([R[L-k][k] if L-k<len(R) else 0 for k in range(L+1)])
    assert A.degree()==L
    lower,upper=minimum(X,i,j)
    if L==20:
        floor,top,imag=6464801,7876867,0
        q=fmpz_poly([-1712,-288,-8,8,1])
        x=fmpz_poly([0,1])
        assert A==A[L]*(x*x-4)**6*q*q(-x)
    else:
        assert L==28
        floor,top,imag=7848295,7938178,1410040
        assert sorted((f.degree(),e) for f,e in A.factor()[1])==[(1,3),(1,9),(16,1)]
    assert box(lower,floor) and box(upper,floor)
    rivals=[]
    for z,m in roots(A):
        if box(z.real,top):
            assert m==1 and z.real>upper
            if imag:
                assert box(abs(z.imag),imag)
            else:
                assert z.imag==0
            rivals.append(z)
        else:
            assert (10**6)*z.real<top
    assert len(rivals)==(2 if imag else 1)
    if imag:
        assert rivals[0].conjugate().overlaps(rivals[1])
    print(X.key,i,j,'degree',L,'floors',floor,top,imag,'leaders',len(rivals))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    ctx.prec=160
    cases=[tuple(map(int,row.split()[1:4]))
           for row in Path(__file__).with_name('collision.log').read_text().splitlines()
           if row.startswith('6 ') and 'failure-linear' in row]
    assert len(cases)==5
    fans=read(Path(sys.argv[1]),6)
    for k,i,j in cases:
        check(Fan([6,k,*fans[k]]),i,j)

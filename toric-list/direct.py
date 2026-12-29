"""Give all critical points as rational functions on a proposed spectrum."""
from math import prod
from flint import fmpz_mat, fmpz_poly
from four import CASES, make, RAYS
from shelling import Fan
from spectrum import classify


def critical_points(X,W):
    """Verify against the Laurent mirror without assuming a multiplication table."""
    A,d = X.matrix(W)
    p = A.charpoly()
    n = X.n
    x = fmpz_poly([0, 1])
    assert p.degree()==n and p.gcd(p.derivative()).degree()==0
    # A row of the adjugate is used only to propose the values below.
    for trial in range(5):
        e = fmpz_mat([[trial**i for i in range(n)]])
        v = e
        rows = []
        for k in reversed(range(n)):
            rows.insert(0,v.tolist()[0])
            v = v*A+p[k]*e
        c = [fmpz_poly(list(t)) for t in zip(*rows)]
        h = c[0]
        if h.gcd(p).degree()==0:
            break
    assert h.gcd(p).degree()==0
    # Proposed weighted monomials have common denominator h(x).
    a = [fmpz_poly() for _ in X.B]
    for j,I in enumerate(X.basis):
        if len(I)==1:
            a[I[0]]=c[j]
    for k in X.faces[0]:
        a[k]=sum(b*a[r] for r,b in X.lin[0][k])
    assert all(z.gcd(p).degree()==0 for z in a)
    assert (d*sum(a)-h*x)%p==0
    for row in zip(*X.B):
        assert sum(t*f for t,f in zip(row,a))%p==0
    # Use an integral basis of rays. Verify its coordinates from scratch.
    F = X.faces[0]
    assert abs(fmpz_mat([X.B[i] for i in F]).det())==1
    def power(j,r):
        return a[j]**r if r>=0 else (h*W[j])**(-r)
    for j,L in enumerate(X.maps[0]):
        assert all(sum(t*X.B[i][k] for t,i in zip(L,F))==X.B[j][k]
                   for k in range(X.d))
        left = a[j]*prod(power(i,-t) for i,t in zip(F,L))
        right = h*W[j]*prod(power(i,t) for i,t in zip(F,L))
        assert (left-right)%p==0
    return n


def low():
    u,v=(1,0),(0,1)
    a,b=(-1,0),(0,-1)
    t=(-1,-1)
    polygons=[[u,v,t],[u,v,a,b],[u,v,t,a],[u,v,t,a,b],[u,v,t,a,b,(1,1)]]
    from itertools import combinations
    from shelling import ray_dot
    representatives=[]
    for B in [[(1,),(-1,)],*polygons]:
        d=len(B[0])
        P=set()
        for F in combinations(B,d):
            A=fmpz_mat(list(F))
            if not A.det():
                continue
            z=tuple(sum(v) for v in A.inv().tolist())
            if all(ray_dot(z,b)<=1 for b in B):
                assert all(t.denominator==1 for t in z)
                P.add(tuple(-int(t) for t in z))
        X=Fan([d,0,B,sorted(P)])
        assert classify(X,cross=True)=="O+"
        representatives.append((d,X.signature))
    assert len(set(representatives))==6
    print("curve and five surfaces: O+")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    low()
    for j,(_,N,*_) in CASES.items():
        X=make(j)
        total=sum(critical_points(X,[s if k in N else 1 for k in range(X.m)])
                  for s in range(1,X.n+2))
        print(j,X.n+1,"interpolation points",total,"critical points")

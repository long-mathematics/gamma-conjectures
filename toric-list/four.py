"""Four counterexamples with a one-parameter separation proof, independent of the tarballs."""
from itertools import combinations
from flint import fmpz_mat, fmpz_poly, fmpq
from path import path
from shelling import Fan, ray_dot
from spectrum import classify

# Primitive generators. The order fixes the local divisor labels in four.md.
RAYS = {
 9: [(-1,0,0,0),(0,0,0,-1),(0,-1,0,0),(0,-1,1,0),(0,1,0,0),
     (0,0,-1,0),(1,0,-2,1)],
 11: [(0,-1,0,0),(-1,0,1,0),(0,0,0,-1),(-1,0,0,1),(-1,0,0,0),
      (-1,1,0,2),(0,0,-1,0),(1,0,0,-1)],
 12: [(-1,0,0,0),(1,0,1,1),(0,0,-1,1),(0,0,-1,0),(0,-1,0,0),
      (-1,1,0,0),(0,0,0,-1),(0,0,0,1)],
 13: [(-1,0,0,0),(0,-1,0,0),(0,0,0,-1),(0,0,-1,0),(-1,0,1,0),
      (1,1,0,2),(0,0,0,1)]
}

# distinguished divisor, non-neighbors, three fiber rays, two base rays,
# nef labels n,r,(s), radius numerator and denominator
CASES = {
    9: (5,[3],   [0,1,6],[2,4],[6,4],117,20),
    11:(3,[2,7], [0,4,5],[1,6],[5,1,7],37,5),
    12:(7,[3,6], [0,1,2],[4,5],[1,5,6],73,10),
    13:(6,[2],   [0,1,5],[3,4],[5,4],15,2)
}


def make(j):
    B = RAYS[j]
    P = set()
    for facet in combinations(B,4):
        A = fmpz_mat(list(facet))
        if not A.det():
            continue
        v = tuple(sum(t) for t in A.inv().tolist())
        if all(ray_dot(v,b)<=1 for b in B):
            assert all(x.denominator==1 for x in v)
            P.add(tuple(-int(x) for x in v))
    return Fan([4,j,B,sorted(P)])


def degrees(j,n,r,s):
    return {9:(n,n,r,0,r,-2*n,n),
            11:(n,r,-s,-2*n,n-r+s,n,r,s),
            12:(n-r,n,n+s,-s,r,r,s,-2*n),
            13:(n-r,n,0,r,r,n,-2*n)}[j]


def test(j):
    X = make(j)
    i,N,A,B,free,a,b = CASES[j]
    star = [m for m,f in enumerate(X.faces) if i in f]
    assert sorted(N)==[r for r in range(X.m) if X.first([i,r])<0]
    assert {frozenset(X.faces[m]) for m in star} == {
            frozenset((i,u,v,k)) for u,v in combinations(A,2) for k in B}
    m=star[0]
    L=X.maps[m]
    h=X.faces[m].index(i)
    assert [v[h] for v in L]==[1 if l==i else
               -1 if l in N else 2 if l==free[0] else 0 for l in range(X.m)]
    # The two base rays give opposite primitive vectors modulo the
    # projective plane fiber span in the link.
    u,v = B
    col = X.faces[m].index(next(r for r in B if r in X.faces[m]))
    assert L[u][col]+L[v][col]==0 and abs(L[u][col])==1
    jump = tuple(vv+ww for p,(vv,ww) in enumerate(zip(L[u],L[v])) if p!=h)
    if j==9:
        assert jump==(0,0,0)
    else:
        target={11:4,12:0,13:0}[j]
        assert jump==tuple(t for k,t in enumerate(L[target]) if k!=h)
    assert all(L[r][col]==0 for r in A)
    assert all(sum(L[r][k] for r in A)==0 for k in range(4) if k!=h)
    for k in free:
        assert all(row[f.index(k)] <= int(l==k)
                   for f,M in zip(X.faces,X.maps) if k in f
                   for l,row in enumerate(M))

    E=[int(k in N) for k in range(X.m)]
    assert fmpz_mat([*zip(*X.B),E]).rank()==5
    for n in range(len(free)):
        d=degrees(j,*[int(k==n) for k in range(3)])
        assert all(ray_dot(d,v)==0 for v in (*zip(*X.B),E))
        assert [d[k] for k in free]==[int(k==n) for k in range(len(free))]

    P,k=path(X,E,a,b)
    x=fmpz_poly([0,1])
    assert P=={
       9:(x-6)*(x+2)**5*(x-2)**6,
       11:x**7*(x-8)*(x*x+2*x+5)**2*(x+1)**4,
       12:x**7*(x-8)*(x+2)*(x+1)**7,
       13:x**7*(x-8)*(x+1)**4}[j]
    assert 3*b<a<(6 if j==9 else 8)*b
    code,Q,den,(lo,hi),winner = classify(X,None,True,True)
    assert code=="O-" and hi*b<a and winner*b>a
    widths = [max(row) for row in zip(*X.slack)]
    W = [2 if u==min(widths) else 1 for u in widths]
    assert classify(X,W,True)=="O+"
    print(j,"rank",X.n,"radius",str(fmpq(a,b)),"resultant degree",k,
          "all ones",code,"adjusted","".join(map(str,W)),"O+")


def short_example():
    x=fmpz_poly([0,1])
    X=make(13)
    P,d=X.polynomial()
    h=x**6-6*x**5-27*x**4+202*x**3-594*x**2-3228*x+8981
    g=x**6+2*x**5-11*x**4-142*x**3-186*x**2-436*x-91
    assert P==g*h and d==1 and P.gcd(P.derivative()).degree()==0
    assert {frozenset(v) for v in X.faces}=={frozenset((i,j,k,l))
           for i in (2,6) for j in (3,4) for k,l in combinations([0,1,5],2)}
    for sign,p,k,steps in [(-1,h,5,2),(1,g,6,1)]:
        eq=x**6-(1+sign*2*x)*(1+x)**2
        numer=5*x*(1+x)+x**2+sign*2*(1+x)
        assert sum(c*numer**j*x**(18-3*j) for j,c in enumerate(p.coeffs()))%eq==0
        for _ in range(steps):
            p=fmpz_poly(p.coeffs()[::2])**2-x*fmpz_poly(p.coeffs()[1::2])**2
        terms=[abs(c)*7**(j*(2**steps)) for j,c in enumerate(p.coeffs())]
        assert 2*terms[k]>sum(terms)
    print("fourfold 13: two elimination identities and two radius-seven counts")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for j in CASES:
        test(j)
    short_example()

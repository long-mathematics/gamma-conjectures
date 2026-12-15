"""Check prime content of quantum Euler powers by exact Fourier inversion.

Use integral cyclic polynomials representing values at a primitive 2r-th
root. To read the rational coefficient after summing over root subsets,
average over all Galois conjugates with the integer Ramanujan sum.
"""
from functools import cache
from itertools import combinations, permutations
from math import ceil, floor, gcd, prod
from fractions import Fraction


@cache
def factors(n):
    return {p: valuation(n,p) for p in range(2,n+1)
            if n%p == 0 and all(p % j for j in range(2,p))}


def valuation(n,p):
    assert n>0
    e=0
    while n % p == 0:
        n//=p
        e+=1
    return e


def summation(n):
    def term(a):
        divisor=n//gcd(n,a)
        primes=factors(divisor)
        if any(e>1 for e in primes.values()):
            return 0
        return (-1)**len(primes)*phi//prod(p-1 for p in primes)
    phi=prod((p-1)*p**(a-1) for p,a in factors(n).items())
    return [term(i) for i in range(n)]


def handle_slope(k,r,p,a):
    assert r % p**a==0 and r % p**(a+1)!=0
    w=[0]+[Fraction(1,(p-1)*p**(j-1)) for j in range(1,a+1)]+[0]
    return sum((w[j]-w[j+1])*(k%p**j)*(p**j-k%p**j) for j in range(1,a+1))


def shift_diff(pol,x,y):
    return [pol[i-x]-pol[i-y] for i in range(len(pol))]


def delta_term(n,I,J,perms):
    # det(t^(-I_i J_j)) at a primitive n-th root t.
    out=[0]*n
    for perm,sgn in perms:
        out[-sum(x*J[j] for x,j in zip(I,perm))%n]+=sgn
    return [(j,d) for j,d in enumerate(out) if d]


def verify(k,r,gmax):
    # The square matrix of k by k Fourier minors has orthogonal
    # columns of squared length r^k. Thus the numerator of a Schur
    # coefficient of E^g is the scalar product of E^g times the
    # Vandermonde minor with the corresponding Fourier minor.
    n=2*r
    roots=tuple(2*i+(k-1)%2 for i in range(r))
    ram=summation(n)
    denominator=ram[0]*r**k
    f=k*(r-k)
    subsets=list(combinations(range(r),k))
    rho=k*(k-1)//2
    phase=[(sum(J)-rho)%r for J in subsets]
    perms=[(a,(-1)**sum(x>y for j,x in enumerate(a) for y in a[j+1:]))
           for a in permutations(range(k))]
    result=[[0]*len(subsets) for _ in range(gmax+1)]
    for I in combinations(roots,k):
        pol=[1]+[0]*(n-1)
        for x,y in combinations(I,2):
            pol=shift_diff(pol,y,x)
        # Build only the minors that occur by grading.
        needed={g*f%r for g in range(gmax+1)}
        minors={j:delta_term(n,I,J,perms)
                for j,J in enumerate(subsets) if phase[j] in needed}
        for g in range(gmax+1):
            if g:
                for x in I:
                    for y in roots:
                        if y not in I:
                            pol=shift_diff(pol,x,y)
            avg=[sum(t*ram[(j+h)%n] for h,t in enumerate(pol)) for j in range(n)]
            for j,terms in minors.items():
                if phase[j]==g*f%r:
                    result[g][j]+=sum(avg[h]*t for h,t in terms)
    assert result[0]==[denominator]+[0]*(len(subsets)-1)
    contents=[]
    for g,row in enumerate(result[1:],1):
        assert all(v%denominator==0 and (v>0)==(phase[j]==g*f%r)
                   for j,v in enumerate(row)),(k,r,g,row)
        C=gcd(*row)//denominator
        contents.append(C)
        assert C>0
        for p,a in factors(r).items():
            slope=handle_slope(k,r,p,a)
            lo=valuation(r//gcd(r,k),p)+ceil((g-1)*slope)
            hi=floor(g*slope)
            v=valuation(C,p)
            assert lo<=v<=hi,(k,r,g,p,v,lo,hi)
            C//=p**v
        assert C==1
    return contents


def check():
    total=0
    gmax=12
    for r in range(2,11):
        # Grassmannian duality exchanges k with r-k.
        for k in range(1,r//2+1):
            content=verify(k,r,gmax)
            total+=len(content)
            if k==2 and r==5:
                assert content==[5**(3*g//2) for g in range(1,gmax+1)]
            print(f"Gr({k},{r}) first four contents: {content[:4]}")
    print(f"{total} exact Euler-power contents through r=10 and g=12 passed.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check()

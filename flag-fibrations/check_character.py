"""Exact check of the section character in Z[zeta_(2r)] for each subset.
Integer coefficients with a cyclotomic remainder, independent of mpmath.
"""
from functools import cache
from itertools import combinations
from math import comb

def divide_monic(a,b):
    a=list(a)
    q=[0]*(len(a)-len(b)+1)
    assert b[-1]==1
    for j in reversed(range(len(q))):
        q[j]=a[j+len(b)-1]
        for h,x in enumerate(b):
            a[j+h]-=x*q[j]
    return q,a[:len(b)-1]

@cache
def cyclotomic(n):
    f=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            f,rem=divide_monic(f,cyclotomic(d))
            assert not any(rem)
    return tuple(f)

def trial(r,k,J):
    n=2*r
    # A cyclic coefficient array represents Z[X]/(X^(2r)-1).
    h=[[0]*n for _ in range(r-k+1)]
    h[0][0]=1
    for j in J:
        shift=(k-1+2*j)%n
        for a in range(1,r-k+1):
            for v,t in enumerate(h[a-1]):
                h[a][(v+shift)%n]+=t
    assert sum(h[-1])==comb(r-1,k-1)
    exponent=-(k*(k-1)+2*sum(J))
    h[-1][exponent%n]-=1
    _,rem=divide_monic(h[-1],cyclotomic(n))
    assert not any(rem), (r,k,J,rem)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    seen=0
    for r in range(2,13):
        for k in range(1,r):
            for J in combinations(range(r),k):
                trial(r,k,J)
                seen+=1
    assert seen==sum(2**r-2 for r in range(2,13))
    print(f"{seen} exact cyclotomic section-character checks passed for ranks 2 through 12.")

